from app.core.plugin_runtime.lifecycle.plugin_lifecycle_manager import PluginLifecycleManager

manager = PluginLifecycleManager()

started = manager.start("KnowledgePlugin")
print(started)

assert started["running"] is True

stopped = manager.stop("KnowledgePlugin")
print(stopped)

assert stopped["running"] is False

print("PASS | Plugin Lifecycle Manager")
