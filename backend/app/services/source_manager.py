"""原文管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SourceManagerService(BaseModuleService):
    MODULE = "source_manager"
    ENTITY = "原文档案"
    OPERATION_TERM = "提交翻译"
    ACTION_HOLD = None
    LIST_FIELDS = ["档案编号", "原文标题", "语言", "领域分类", "字数", "翻译状态", "上传人", "上传时间"]
    REQUIRED_FIELDS = ["档案编号", "原文标题", "语言"]
    STATUS_ORDER = ["待翻译", "翻译中", "已翻译", "已归档"]
    ACTION_RULES = {"提交翻译": "翻译中", "指派翻译": "翻译中", "归档": "已归档"}
    NEGATIVE_ACTIONS = []
