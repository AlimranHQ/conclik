class PluginLoader:

    def load(self, plugin_name):

        return {
            "status": "plugin_loaded",
            "plugin": plugin_name,
            "loaded": True
        }
