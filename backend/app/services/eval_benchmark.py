"""模型评估领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class EvalBenchmarkService(BaseModuleService):
    MODULE = "eval_benchmark"
    ENTITY = "评估报告"
    OPERATION_TERM = "启动评估"
    ACTION_HOLD = None
    LIST_FIELDS = ["评估模型", "测试集", "评分相关性", "错误识别率", "评估状态", "评估人", "评估时间"]
    REQUIRED_FIELDS = ["评估模型", "测试集", "评分相关性"]
    STATUS_ORDER = ["评估中", "已完成", "评估失败"]
    ACTION_RULES = {"启动评估": "评估中", "查看报告": "已完成", "对比版本": "评估中"}
    NEGATIVE_ACTIONS = []
