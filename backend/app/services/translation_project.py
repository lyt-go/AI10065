"""翻译项目领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TranslationProjectService(BaseModuleService):
    MODULE = "translation_project"
    ENTITY = "项目档案"
    OPERATION_TERM = "启动项目"
    ACTION_HOLD = None
    LIST_FIELDS = ["项目编号", "项目名称", "语言对", "专业领域", "字数统计", "质量标准", "项目状态", "负责人"]
    REQUIRED_FIELDS = ["项目编号", "项目名称", "语言对"]
    STATUS_ORDER = ["进行中", "已完成", "已暂停", "已关闭"]
    ACTION_RULES = {"启动项目": "进行中", "暂停项目": "已暂停", "关闭项目": "已关闭"}
    NEGATIVE_ACTIONS = []
