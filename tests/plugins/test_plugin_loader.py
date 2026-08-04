from app.core.plugins.plugin_loader import PluginLoader


def test_plugin_loader():
    loader = PluginLoader()

    loader.load_plugin(
        "sample_plugin",
        {
            "version": "1.0.0",
            "enabled": True
        }
    )

    assert loader.is_loaded("sample_plugin") is True

    plugin = loader.get_plugin("sample_plugin")

    assert plugin["version"] == "1.0.0"
    assert plugin["enabled"] is True

    assert loader.get_plugin("unknown_plugin") is None

    loader.unload_plugin("sample_plugin")

    assert loader.is_loaded("sample_plugin") is False

    status = loader.status()

    assert status["loaded_plugins"] == 0

    print("PASS | Plugin Loader")


if __name__ == "__main__":
    test_plugin_loader()
