class AutonomyStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, autonomy, state):

        record = {
            "autonomy": autonomy,
            "state": state,
            "successful": state == "completed"
        }

        self.states.append(record)

        return {
            "status": "autonomy_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "autonomy_states_available",
            "states": self.states,
            "count": len(self.states)
        }
