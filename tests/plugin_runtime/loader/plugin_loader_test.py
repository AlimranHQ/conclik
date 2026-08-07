from app.core.plugin_runtime.loader.plugin_loader import PluginLoader

loader = PluginLoader()

result = loader.load("KnowledgePlugin")

print(result)

assert result["status"] == "plugin_loaded"
assert result["loaded"] is True

print("PASS | Plugin Loader")
