from app.core.plugin_runtime.manager.plugin_manager import PluginManager

manager = PluginManager()

result = manager.initialize(
    "KnowledgePlugin",
    "1.0"
)

print(result)

assert result["status"] == "plugin_manager_ready"
assert result["runtime"]["running"] is True

print("PASS | Plugin Manager")
