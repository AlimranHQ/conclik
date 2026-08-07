class WorkflowDefinitionEngine:

    def create(self, name, trigger, actions):

        return {
            "status": "workflow_created",
            "workflow": {
                "name": name,
                "trigger": trigger,
                "actions": actions,
                "steps": len(actions),
                "enabled": True
            }
        }
