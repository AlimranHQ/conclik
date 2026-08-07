class WorkflowTriggerEngine:

    def evaluate(self, trigger, current_time):

        activated = trigger == current_time

        return {
            "status": "trigger_evaluated",
            "trigger": trigger,
            "current_time": current_time,
            "activated": activated
        }
