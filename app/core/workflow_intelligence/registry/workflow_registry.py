class WorkflowRegistry:

    def __init__(self):
        self.workflows = {}


    def register(self, name, workflow_type):

        self.workflows[name] = {
            "type": workflow_type,
            "active": True
        }

        return {
            "status": "workflow_registered",
            "workflow": name,
            "type": workflow_type,
            "count": len(self.workflows)
        }


    def list_workflows(self):

        return {
            "status": "workflows_available",
            "workflows": self.workflows,
            "count": len(self.workflows)
        }
