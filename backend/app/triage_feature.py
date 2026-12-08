"""Local TF-IDF 翻译质量评估器 with abstention and reviewed examples for AI10065."""
from collections import Counter
from contextlib import closing
from math import log, sqrt
import os
from pathlib import Path
import re
import sqlite3

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/translation", tags=["翻译质量评估器"])
SAMPLES = {
    "优秀译文": [
        "The original text is perfectly rendered in the target language",
        "术语使用准确语言流畅自然毫无翻译腔",
        "译文准确传达了原文的专业含义和风格特点",
        "句式转换恰当完全符合目标语言的表达习惯"
    ],
    "合格译文": [
        "基本传达了原文意思但个别用词可以更精准",
        "译文可读性尚可存在一些轻微的语法问题",
        "整体意思没有偏差但部分句子结构可以优化",
        "意思表达清楚但语言不够地道自然"
    ],
    "需修改": [
        "关键术语翻译有误需要重新核对",
        "多处语法错误影响了对原文的理解",
        "译文存在明显的漏译和错译需要补充修正",
        "长句处理不当导致意思含混需要重新组织"
    ],
    "不合格": [
        "译文完全背离了原文的意思无法使用",
        "大量术语翻译错误基本无法理解译文内容",
        "原文的核心信息全部丢失需要重新翻译",
        "语法错误严重且多处内容与原文不符"
    ]
}

class Input(BaseModel):
    text: str = Field(min_length=2, max_length=1500, pattern=r"\S")

class Review(BaseModel):
    label: str

def connect():
    path = Path(os.environ.get("TRANSLATION_DB", "runtime/translation.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute(
        "CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, text TEXT NOT NULL, suggested TEXT, score REAL, example TEXT, reviewed TEXT)"
    )
    return db

def tokens(text):
    chunks = re.findall(r"[\u3400-\u9fff]+|[a-z0-9]+", text.lower())
    return Counter(
        token
        for chunk in chunks
        for token in (
            [chunk]
            if chunk.isascii() or len(chunk) == 1
            else [chunk[i : i + 2] for i in range(len(chunk) - 1)]
        )
    )

def classify(text, examples):
    documents = [tokens(sample) for _, sample in examples]
    frequency = Counter(term for doc in documents for term in doc)

    def vector(counts):
        return {
            t: (1 + log(n)) * (1 + log((1 + len(documents)) / (1 + frequency[t])))
            for t, n in counts.items()
        }

    query = vector(tokens(text))
    query_norm = sqrt(sum(v * v for v in query.values()))
    scores = {}
    for (label, sample), doc in zip(examples, documents):
        vec = vector(doc)
        denom = query_norm * sqrt(sum(v * v for v in vec.values()))
        sim = sum(v * vec.get(t, 0) for t, v in query.items()) / denom if denom else 0
        if label not in scores or sim > scores[label][0]:
            scores[label] = (sim, sample)
    ranked = sorted(scores, key=lambda label: scores[label][0], reverse=True)
    best = ranked[0]
    score, sample = scores[best]
    runner_up = scores[ranked[1]][0] if len(ranked) > 1 else 0.0
    certain = score >= 0.18 and score - runner_up >= 0.055
    return (best if certain else None, round(score, 4), sample if score else None)

@router.post("/predict")
def predict(item: Input):
    text = item.text.strip()
    if len(text) < 2:
        raise HTTPException(422, "请至少输入两个字符")
    with closing(connect()) as db, db:
        base = [(k, s) for k, samples in SAMPLES.items() for s in samples]
        corpus = {sample: label for label, sample in base}
        for row in db.execute(
            "SELECT text,reviewed FROM records WHERE reviewed IS NOT NULL ORDER BY id"
        ):
            corpus[row["text"]] = row["reviewed"]
        label, score, source = classify(text, [(k, s) for s, k in corpus.items()])
        cursor = db.execute(
            "INSERT INTO records(text,suggested,score,example) VALUES(?,?,?,?)",
            (text, label, score, source),
        )
        return dict(
            id=cursor.lastrowid,
            text=text,
            suggested=label,
            score=score,
            example=source,
            reviewed=None,
        )

@router.get("/recent")
def recent():
    with closing(connect()) as db:
        return {
            "labels": list(SAMPLES),
            "items": [
                dict(r)
                for r in db.execute("SELECT * FROM records ORDER BY id DESC LIMIT 25")
            ],
        }

@router.post("/{item_id}/review")
def review(item_id: int, item: Review):
    if item.label not in SAMPLES:
        raise HTTPException(422, "未知标签")
    with closing(connect()) as db, db:
        if not db.execute(
            "UPDATE records SET reviewed=? WHERE id=?", (item.label, item_id)
        ).rowcount:
            raise HTTPException(404, "记录不存在")
        return dict(id=item_id, reviewed=item.label)
