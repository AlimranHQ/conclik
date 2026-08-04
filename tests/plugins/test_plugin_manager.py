from app.core.plugins.plugin_manager import PluginManager


def test_plugin_manager():
    manager = PluginManager()

    manager.register_plugin(
        "sample_plugin",
        {
            "version": "1.0.0",
            "enabled": True
        }
    )

    assert manager.has_plugin("sample_plugin") is True

    plugin = manager.get_plugin("sample_plugin")

    assert plugin["version"] == "1.0.0"
    assert plugin["enabled"] is True

    assert manager.get_plugin("unknown_plugin") is None

    manager.unregister_plugin("sample_plugin")

    assert manager.has_plugin("sample_plugin") is False

    status = manager.status()

    assert status["plugins"] == 0

    print("PASS | Plugin Manager")


if __name__ == "__main__":
    test_plugin_manager()
