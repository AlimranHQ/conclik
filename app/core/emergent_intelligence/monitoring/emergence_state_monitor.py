class EmergenceStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, emergence, state):

        record = {
            "emergence": emergence,
            "state": state,
            "stable": state == "active"
        }

        self.states.append(record)

        return {
            "status": "emergence_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "emergence_states_available",
            "states": self.states,
            "count": len(self.states)
        }
