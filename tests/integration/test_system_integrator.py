from app.core.integration.system_integrator import SystemIntegrator


class DummyComponent:
    pass


def test_system_integrator():
    integrator = SystemIntegrator()

    runtime = DummyComponent()
    storage = DummyComponent()

    integrator.register("runtime", runtime)
    integrator.register("storage", storage)

    assert integrator.has("runtime") is True
    assert integrator.has("storage") is True
    assert integrator.has("network") is False

    assert integrator.get("runtime") is runtime
    assert integrator.get("storage") is storage
    assert integrator.get("network") is None

    assert integrator.component_count() == 2

    status = integrator.status()

    assert status["components"] == 2

    print("PASS | System Integrator")


if __name__ == "__main__":
    test_system_integrator()
