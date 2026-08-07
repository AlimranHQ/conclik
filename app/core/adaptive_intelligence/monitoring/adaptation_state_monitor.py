class AdaptationStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, strategy, state):

        record = {
            "strategy": strategy,
            "state": state,
            "successful": state == "optimized"
        }

        self.states.append(record)

        return {
            "status": "adaptation_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "adaptation_states_available",
            "states": self.states,
            "count": len(self.states)
        }
