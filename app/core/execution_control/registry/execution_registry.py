class ExecutionRegistry:

    def __init__(self):
        self.executions = {}


    def register(self, name, execution_type):

        self.executions[name] = {
            "type": execution_type,
            "active": True
        }

        return {
            "status": "execution_registered",
            "execution": name,
            "type": execution_type,
            "count": len(self.executions)
        }


    def list_executions(self):

        return {
            "status": "executions_available",
            "executions": self.executions,
            "count": len(self.executions)
        }
