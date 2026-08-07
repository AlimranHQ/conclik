class SelfStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, capability, state):

        record = {
            "capability": capability,
            "state": state,
            "self_aware": state == "active"
        }

        self.states.append(record)

        return {
            "status": "self_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "self_states_available",
            "states": self.states,
            "count": len(self.states)
        }
