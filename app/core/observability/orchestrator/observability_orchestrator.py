from app.core.observability.logging.central_logger import CentralLogger
from app.core.observability.metrics.metrics_collector import MetricsCollector
from app.core.observability.audit.audit_trail import AuditTrail


class ObservabilityOrchestrator:

    def __init__(self):

        self.logger = CentralLogger()
        self.metrics = MetricsCollector()
        self.audit = AuditTrail()


    def collect(self):

        log = self.logger.log(
            "INFO",
            "KnowledgeService",
            "Analysis completed"
        )

        metric = self.metrics.record(
            "requests_processed",
            100,
            "APIGateway"
        )

        audit = self.audit.record(
            "enterprise_admin",
            "analyze",
            "Enterprise AI Report"
        )

        return {
            "status": "observability_ready",
            "logging": log,
            "metrics": metric,
            "audit": audit
        }
