"""高级审校领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SeniorReviewService(BaseModuleService):
    MODULE = "senior_review"
    ENTITY = "审校复核记录"
    OPERATION_TERM = "领取审校"
    ACTION_HOLD = None
    LIST_FIELDS = ["复核编号", "评估结果", "审校人", "审校意见", "审校结论", "审校时间", "是否采纳", "是否反馈"]
    REQUIRED_FIELDS = ["复核编号", "评估结果", "审校人"]
    STATUS_ORDER = ["待审校", "审校中", "已确认", "已纠正"]
    ACTION_RULES = {"领取审校": "审校中", "确认结果": "已确认", "纠正结果": "已纠正"}
    NEGATIVE_ACTIONS = []
