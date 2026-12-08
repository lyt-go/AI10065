"""监控看板领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class MonitorDashboardService(BaseModuleService):
    MODULE = "monitor_dashboard"
    ENTITY = "监控面板"
    OPERATION_TERM = "查看详情"
    ACTION_HOLD = None
    LIST_FIELDS = ["监控指标", "项目范围", "当前值", "变化趋势", "异常标记", "更新时间", "负责人"]
    REQUIRED_FIELDS = ["监控指标", "项目范围", "当前值"]
    STATUS_ORDER = ["正常", "需关注", "异常"]
    ACTION_RULES = {"查看详情": "正常", "标记已读": "正常", "创建告警": "正常"}
    NEGATIVE_ACTIONS = []
