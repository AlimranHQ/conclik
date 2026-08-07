class CognitiveStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, component, state):

        record = {
            "component": component,
            "state": state,
            "healthy": state == "active"
        }

        self.states.append(record)

        return {
            "status": "cognitive_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "cognitive_states_available",
            "states": self.states,
            "count": len(self.states)
        }
