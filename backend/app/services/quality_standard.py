"""质量标准领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class QualityStandardService(BaseModuleService):
    MODULE = "quality_standard"
    ENTITY = "质量等级"
    OPERATION_TERM = "启用标准"
    ACTION_HOLD = None
    LIST_FIELDS = ["等级编码", "等级名称", "评分区间", "错误容忍度", "适用场景", "判定标准", "创建人", "更新时间"]
    REQUIRED_FIELDS = ["等级编码", "等级名称", "评分区间"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用标准": "已启用", "停用标准": "已停用", "更新判定": "已启用"}
    NEGATIVE_ACTIONS = ["停用标准"]
