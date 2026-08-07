class EvolutionStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, evolution, state):

        record = {
            "evolution": evolution,
            "state": state,
            "evolved": state == "completed"
        }

        self.states.append(record)

        return {
            "status": "evolution_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "evolution_states_available",
            "states": self.states,
            "count": len(self.states)
        }
