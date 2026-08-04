from app.core.plugins.plugin_registry import PluginRegistry


def test_plugin_registry():
    registry = PluginRegistry()

    registry.register(
        "sample_plugin",
        {
            "name": "Sample Plugin",
            "version": "1.0.0"
        }
    )

    assert registry.exists("sample_plugin") is True

    plugin = registry.get("sample_plugin")

    assert plugin["name"] == "Sample Plugin"
    assert plugin["version"] == "1.0.0"

    assert registry.get("unknown_plugin") is None

    registry.unregister("sample_plugin")

    assert registry.exists("sample_plugin") is False

    status = registry.status()

    assert status["registered_plugins"] == 0

    print("PASS | Plugin Registry")


if __name__ == "__main__":
    test_plugin_registry()
