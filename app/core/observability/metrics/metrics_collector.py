class MetricsCollector:

    def __init__(self):
        self.metrics = []

    def record(self, name, value, service):

        metric = {
            "name": name,
            "value": value,
            "service": service
        }

        self.metrics.append(metric)

        return {
            "status": "metric_recorded",
            "metric": metric,
            "count": len(self.metrics)
        }

    def list_metrics(self):

        return {
            "status": "metrics_available",
            "metrics": self.metrics,
            "count": len(self.metrics)
        }
