"""错误类型领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ErrorTypeService(BaseModuleService):
    MODULE = "error_type"
    ENTITY = "错误分类"
    OPERATION_TERM = "启用类型"
    ACTION_HOLD = None
    LIST_FIELDS = ["类型编码", "错误名称", "严重程度", "典型示例", "扣分值", "适用语言对", "创建人", "启用状态"]
    REQUIRED_FIELDS = ["类型编码", "错误名称", "严重程度"]
    STATUS_ORDER = ["草稿", "已启用", "已停用"]
    ACTION_RULES = {"启用类型": "已启用", "停用类型": "已停用", "更新示例": "已启用"}
    NEGATIVE_ACTIONS = ["停用类型"]
