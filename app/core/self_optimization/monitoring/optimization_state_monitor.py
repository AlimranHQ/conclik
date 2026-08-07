class OptimizationStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, optimization, state):

        record = {
            "optimization": optimization,
            "state": state,
            "successful": state == "optimized"
        }

        self.states.append(record)

        return {
            "status": "optimization_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "optimization_states_available",
            "states": self.states,
            "count": len(self.states)
        }
