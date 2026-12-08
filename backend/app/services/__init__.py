"""领域服务注册表：通用资源路由按模块 key 分派到独立业务服务。"""
from __future__ import annotations

from app.services.base import BaseModuleService
from app.services.translation_project import TranslationProjectService
from app.services.source_manager import SourceManagerService
from app.services.error_type import ErrorTypeService
from app.services.quality_standard import QualityStandardService
from app.services.annotation_project import AnnotationProjectService
from app.services.annotation_audit import AnnotationAuditService
from app.services.eval_corpus import EvalCorpusService
from app.services.model_registry import ModelRegistryService
from app.services.training_runner import TrainingRunnerService
from app.services.eval_benchmark import EvalBenchmarkService
from app.services.qa_service import QaServiceService
from app.services.senior_review import SeniorReviewService
from app.services.improvement_feedback import ImprovementFeedbackService
from app.services.term_glossary import TermGlossaryService
from app.services.project_report import ProjectReportService
from app.services.monitor_dashboard import MonitorDashboardService
from app.services.notify_center import NotifyCenterService
from app.services.data_export import DataExportService
from app.services.archive_service import ArchiveServiceService
from app.services.system_config import SystemConfigService

SERVICES: dict[str, BaseModuleService] = {
    "translation_project": TranslationProjectService(),
    "source_manager": SourceManagerService(),
    "error_type": ErrorTypeService(),
    "quality_standard": QualityStandardService(),
    "annotation_project": AnnotationProjectService(),
    "annotation_audit": AnnotationAuditService(),
    "eval_corpus": EvalCorpusService(),
    "model_registry": ModelRegistryService(),
    "training_runner": TrainingRunnerService(),
    "eval_benchmark": EvalBenchmarkService(),
    "qa_service": QaServiceService(),
    "senior_review": SeniorReviewService(),
    "improvement_feedback": ImprovementFeedbackService(),
    "term_glossary": TermGlossaryService(),
    "project_report": ProjectReportService(),
    "monitor_dashboard": MonitorDashboardService(),
    "notify_center": NotifyCenterService(),
    "data_export": DataExportService(),
    "archive_service": ArchiveServiceService(),
    "system_config": SystemConfigService(),
}


def service_for(module: str) -> BaseModuleService | None:
    return SERVICES.get(module)
