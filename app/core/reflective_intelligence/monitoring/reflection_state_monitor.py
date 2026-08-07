class ReflectionStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, reflection, state):

        record = {
            "reflection": reflection,
            "state": state,
            "improved": state == "completed"
        }

        self.states.append(record)

        return {
            "status": "reflection_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "reflection_states_available",
            "states": self.states,
            "count": len(self.states)
        }
