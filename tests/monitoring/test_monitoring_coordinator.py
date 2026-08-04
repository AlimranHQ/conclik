from app.core.monitoring.monitoring_coordinator import MonitoringCoordinator


def test_monitoring_coordinator():
    coordinator = MonitoringCoordinator()

    coordinator.record_metric("tasks_completed", 5)

    coordinator.update_health(
        "worker-1",
        "healthy"
    )

    coordinator.log_event(
        "task_completed",
        "execution_engine"
    )

    coordinator.record_performance(
        "task_execution",
        2.5
    )

    status = coordinator.status()

    assert status["metrics"]["metrics_count"] == 1
    assert status["health"]["tracked_components"] == 1
    assert status["events"]["events"] == 1
    assert status["performance"]["tracked_operations"] == 1

    print("PASS | Monitoring Coordinator")


if __name__ == "__main__":
    test_monitoring_coordinator()
