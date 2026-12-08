# 智能翻译质量评估与校对系统

对机器翻译结果进行自动质量评估和校对，审校标注翻译质量等级和错误类型，训练评估模型后自动评分并标注修改建议，经高级审校复核后持续提升翻译质量。

界面使用 Vue 3 + Vite + TypeScript，服务使用 FastAPI（Python）。
两边各自独立启动，前端 dev server 已关掉自动打开页面，启动后按终端打印的地址手工打开。

## 目录结构

```text
.
├── frontend/                 Vue 3 + Vite + TypeScript 前端
│   ├── src/views/WorkbenchView.vue|tsx  全部模块共享工作台
│   ├── src/data/modules.ts              18个业务模块配置
│   ├── src/api/              统一请求封装
│   └── vite.config.ts        dev server 配置（open: false）
├── backend/                  FastAPI（Python） 后端
│   ├── app/routers/resource.py  通用查询/导出/登记/动作接口
│   ├── app/services/<key>.py    每个模块独立领域逻辑
│   ├── app/services/base.py     共享服务骨架
│   └── app/store.py          内存数据仓库与示例数据
├── .gitignore
└── docker-compose.yml
```

## 启动

### 后端

```bash
cd backend
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
./run.sh
```

健康检查：`curl http://127.0.0.1:8000/api/health`

### 前端

```bash
cd frontend
npm ci
npm run dev
```

前端默认监听 `http://127.0.0.1:5173/`，dev server 不会自动打开浏览器，
需要自己访问。`/api` 由 vite 代理到后端 `http://127.0.0.1:8000`。

## 业务模块

| 模块 | 目录 | 业务对象 | 主要字段 |
| --- | --- | --- | --- |
| 翻译项目 | `translation_project` | 项目档案 | 项目编号、项目名称、语言对 |
| 原文管理 | `source_manager` | 原文档案 | 档案编号、原文标题、语言 |
| 错误类型 | `error_type` | 错误分类 | 类型编码、错误名称、严重程度 |
| 质量标准 | `quality_standard` | 质量等级 | 等级编码、等级名称、评分区间 |
| 标注项目 | `annotation_project` | 标注批次 | 批次名称、译文数量、标注规范 |
| 标注审核 | `annotation_audit` | 审核记录 | 审核对象、审核人、合格率 |
| 评估语料 | `eval_corpus` | 训练样本 | 样本ID、原文摘要、译文摘要 |
| 模型注册 | `model_registry` | 模型版本 | 版本号、模型架构、训练样本量 |
| 训练执行 | `training_runner` | 训练任务 | 任务名称、目标模型、训练样本量 |
| 模型评估 | `eval_benchmark` | 评估报告 | 评估模型、测试集、评分相关性 |
| 质量评估 | `qa_service` | 评估任务 | 任务编号、评估译文、评估模型 |
| 高级审校 | `senior_review` | 审校复核记录 | 复核编号、评估结果、审校人 |
| 改进反馈 | `improvement_feedback` | 反馈记录 | 记录编号、评估结果、问题模式 |
| 术语库 | `term_glossary` | 术语词条 | 词条编号、源语言术语、目标语言术语 |
| 项目报告 | `project_report` | 分析报告 | 报告编号、关联项目、质量评分 |
| 监控看板 | `monitor_dashboard` | 监控面板 | 监控指标、项目范围、当前值 |
| 通知中心 | `notify_center` | 通知记录 | 通知类型、接收人、通知内容 |
| 数据导出 | `data_export` | 导出任务 | 任务名称、导出内容、数据格式 |
| 归档服务 | `archive_service` | 归档任务 | 任务名称、数据类型、归档范围 |
| 系统配置 | `system_config` | 系统参数 | 参数名称、参数值、参数说明 |

## 约定

- 全部模块共享`frontend/src/views/WorkbenchView.vue|tsx`和一套资源路由。
- 各模块的校验和状态流转位于对应的服务文件中。
- 列表接口统一返回 `{ items, total, page, size }`，动作接口统一返回 `{ ok, message }`。
- 状态流转只允许在 `app/services` 里改，路由层不做业务判断。

## 工作台使用

分类器在本机用带标签的反馈样本构建 TF-IDF 向量，按余弦相似度寻找邻近样本。样本不足或类别分数接近时转人工复核，复核记录会进入后续预测。无需模型密钥。
