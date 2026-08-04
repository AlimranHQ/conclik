from app.core.integration.health_checker import HealthChecker


def test_health_checker():
    checker = HealthChecker()

    checker.set_status("runtime", True)
    checker.set_status("storage", True)
    checker.set_status("network", False)

    assert checker.is_healthy("runtime") is True
    assert checker.is_healthy("storage") is True
    assert checker.is_healthy("network") is False
    assert checker.is_healthy("unknown") is False

    status = checker.status()

    assert status["components"] == 3
    assert status["healthy"] is False

    checker.set_status("network", True)

    assert checker.overall_health() is True

    status = checker.status()

    assert status["healthy"] is True

    print("PASS | Health Checker")


if __name__ == "__main__":
    test_health_checker()
