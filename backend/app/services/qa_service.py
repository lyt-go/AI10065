"""质量评估领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class QaServiceService(BaseModuleService):
    MODULE = "qa_service"
    ENTITY = "评估任务"
    OPERATION_TERM = "提交评估"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务编号", "评估译文", "评估模型", "质量评分", "错误标记", "评估耗时", "提交人", "提交时间", "处理状态"]
    REQUIRED_FIELDS = ["任务编号", "评估译文", "评估模型"]
    STATUS_ORDER = ["排队中", "评估中", "已完成", "评估失败"]
    ACTION_RULES = {"提交评估": "排队中", "重新评估": "已完成", "查看报告": "已完成"}
    NEGATIVE_ACTIONS = []
