class PluginRegistry:

    def __init__(self):
        self.plugins = {}

    def register(self, name, version):

        self.plugins[name] = {
            "version": version,
            "enabled": True
        }

        return {
            "status": "plugin_registered",
            "plugin": name,
            "version": version,
            "count": len(self.plugins)
        }

    def list_plugins(self):

        return {
            "status": "plugin_registry_ready",
            "plugins": self.plugins,
            "count": len(self.plugins)
        }
