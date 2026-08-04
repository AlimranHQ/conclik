from app.core.plugins.plugin_manager import PluginManager
from app.core.plugins.plugin_loader import PluginLoader
from app.core.plugins.plugin_registry import PluginRegistry
from app.core.plugins.plugin_policy import PluginPolicy


class PluginCoordinator:
    def __init__(self):
        self.plugin_manager = PluginManager()
        self.plugin_loader = PluginLoader()
        self.plugin_registry = PluginRegistry()
        self.plugin_policy = PluginPolicy()

    def status(self):
        return {
            "manager": self.plugin_manager.status(),
            "loader": self.plugin_loader.status(),
            "registry": self.plugin_registry.status(),
            "policy": self.plugin_policy.status(),
        }
