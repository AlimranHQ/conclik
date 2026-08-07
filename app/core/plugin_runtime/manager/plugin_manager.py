from app.core.plugin_runtime.registry.plugin_registry import PluginRegistry
from app.core.plugin_runtime.loader.plugin_loader import PluginLoader
from app.core.plugin_runtime.lifecycle.plugin_lifecycle_manager import PluginLifecycleManager


class PluginManager:

    def __init__(self):
        self.registry = PluginRegistry()
        self.loader = PluginLoader()
        self.lifecycle = PluginLifecycleManager()

    def initialize(self, plugin_name, version):

        registration = self.registry.register(plugin_name, version)
        loading = self.loader.load(plugin_name)
        started = self.lifecycle.start(plugin_name)

        return {
            "status": "plugin_manager_ready",
            "registration": registration,
            "loading": loading,
            "runtime": started
        }
