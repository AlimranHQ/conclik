from app.core.monitoring.metrics import MetricsCollector
from app.core.monitoring.health_monitor import HealthMonitor
from app.core.monitoring.event_logger import EventLogger
from app.core.monitoring.performance_tracker import PerformanceTracker


class MonitoringCoordinator:
    def __init__(self):
        self.metrics = MetricsCollector()
        self.health = HealthMonitor()
        self.events = EventLogger()
        self.performance = PerformanceTracker()

    def record_metric(self, name: str, value: int = 1):
        self.metrics.increment(name, value)

    def update_health(self, component: str, status: str):
        self.health.update(component, status)

    def log_event(self, event: str, source: str, level: str = "info"):
        self.events.log(event, source, level)

    def record_performance(self, operation: str, duration: float):
        self.performance.record(operation, duration)

    def status(self):
        return {
            "metrics": self.metrics.status(),
            "health": self.health.status(),
            "events": self.events.status(),
            "performance": self.performance.status(),
        }
