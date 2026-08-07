from app.core.plugin_runtime.registry.plugin_registry import PluginRegistry

registry = PluginRegistry()

registry.register(
    "KnowledgePlugin",
    "1.0"
)

registry.register(
    "SearchPlugin",
    "1.0"
)

result = registry.list_plugins()

print(result)

assert result["status"] == "plugin_registry_ready"
assert result["count"] == 2

print("PASS | Plugin Registry Foundation")
