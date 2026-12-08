"""术语库领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TermGlossaryService(BaseModuleService):
    MODULE = "term_glossary"
    ENTITY = "术语词条"
    OPERATION_TERM = "审核通过"
    ACTION_HOLD = None
    LIST_FIELDS = ["词条编号", "源语言术语", "目标语言术语", "所属领域", "使用频率", "审核状态", "创建人", "创建时间"]
    REQUIRED_FIELDS = ["词条编号", "源语言术语", "目标语言术语"]
    STATUS_ORDER = ["草稿", "已审核", "已禁用"]
    ACTION_RULES = {"审核通过": "已审核", "禁用词条": "已禁用", "更新翻译": "已审核"}
    NEGATIVE_ACTIONS = []
