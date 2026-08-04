from app.core.plugins.plugin_coordinator import PluginCoordinator


def test_plugin_coordinator():
    coordinator = PluginCoordinator()

    coordinator.plugin_manager.register_plugin(
        "sample_plugin",
        {
            "version": "1.0.0"
        }
    )

    coordinator.plugin_loader.load_plugin(
        "sample_plugin",
        {
            "loaded": True
        }
    )

    coordinator.plugin_registry.register(
        "sample_plugin",
        {
            "name": "Sample Plugin"
        }
    )

    coordinator.plugin_policy.add_policy(
        "trusted",
        {
            "enabled": True
        }
    )

    status = coordinator.status()

    assert status["manager"]["plugins"] == 1
    assert status["loader"]["loaded_plugins"] == 1
    assert status["registry"]["registered_plugins"] == 1
    assert status["policy"]["policies"] == 1

    print("PASS | Plugin Coordinator")


if __name__ == "__main__":
    test_plugin_coordinator()
