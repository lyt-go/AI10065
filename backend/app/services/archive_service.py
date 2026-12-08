"""归档服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ArchiveServiceService(BaseModuleService):
    MODULE = "archive_service"
    ENTITY = "归档任务"
    OPERATION_TERM = "启动归档"
    ACTION_HOLD = None
    LIST_FIELDS = ["任务名称", "数据类型", "归档范围", "数据量", "归档策略", "归档状态", "操作人", "操作时间"]
    REQUIRED_FIELDS = ["任务名称", "数据类型", "归档范围"]
    STATUS_ORDER = ["等待中", "归档中", "已完成", "已恢复"]
    ACTION_RULES = {"启动归档": "归档中", "恢复数据": "已恢复", "清理数据": "已完成"}
    NEGATIVE_ACTIONS = []
