from app.core.monitoring.metrics import MetricsCollector


def test_metrics():
    metrics = MetricsCollector()

    metrics.increment("tasks_completed")
    metrics.increment("tasks_completed", 4)
    metrics.increment("worker_errors")

    assert metrics.get("tasks_completed") == 5
    assert metrics.get("worker_errors") == 1
    assert metrics.get("unknown_metric") == 0

    all_metrics = metrics.all_metrics()

    assert len(all_metrics) == 2

    status = metrics.status()

    assert status["metrics_count"] == 2

    print("PASS | Metrics Collector")


if __name__ == "__main__":
    test_metrics()
