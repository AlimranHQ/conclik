class ConsciousStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, component, state):

        record = {
            "component": component,
            "state": state,
            "aware": state == "active"
        }

        self.states.append(record)

        return {
            "status": "conscious_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "conscious_states_available",
            "states": self.states,
            "count": len(self.states)
        }
