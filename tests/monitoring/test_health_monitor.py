from app.core.monitoring.health_monitor import HealthMonitor


def test_health_monitor():
    monitor = HealthMonitor()

    monitor.update("worker-1", "healthy")
    monitor.update("worker-2", "unhealthy")
    monitor.update("scheduler", "healthy")

    assert monitor.get_status("worker-1") == "healthy"
    assert monitor.get_status("worker-2") == "unhealthy"
    assert monitor.get_status("unknown") == "unknown"

    assert monitor.is_healthy("worker-1") is True
    assert monitor.is_healthy("worker-2") is False

    all_status = monitor.all_status()

    assert len(all_status) == 3

    status = monitor.status()

    assert status["tracked_components"] == 3

    print("PASS | Health Monitor")


if __name__ == "__main__":
    test_health_monitor()
