from app.core.observability.metrics.metrics_collector import MetricsCollector

collector = MetricsCollector()

collector.record(
    "requests_processed",
    100,
    "APIGateway"
)

result = collector.list_metrics()

print(result)

assert result["status"] == "metrics_available"
assert result["count"] == 1

print("PASS | Metrics Collection Foundation")
