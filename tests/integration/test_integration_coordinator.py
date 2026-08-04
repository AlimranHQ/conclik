from app.core.integration.integration_coordinator import IntegrationCoordinator


def test_integration_coordinator():
    coordinator = IntegrationCoordinator()

    coordinator.system_integrator.register("runtime", object())
    coordinator.health_checker.set_status("runtime", True)
    coordinator.dependency_validator.register("runtime", [])
    coordinator.runtime_validator.set_check("startup", True)

    status = coordinator.status()

    assert status["system_integrator"]["components"] == 1
    assert status["health_checker"]["healthy"] is True
    assert status["dependency_validator"]["valid"] is True
    assert status["runtime_validator"]["valid"] is True

    print("PASS | Integration Coordinator")


if __name__ == "__main__":
    test_integration_coordinator()
