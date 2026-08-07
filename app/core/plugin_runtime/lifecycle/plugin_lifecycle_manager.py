class PluginLifecycleManager:

    def start(self, plugin):

        return {
            "status": "plugin_started",
            "plugin": plugin,
            "running": True
        }

    def stop(self, plugin):

        return {
            "status": "plugin_stopped",
            "plugin": plugin,
            "running": False
        }
