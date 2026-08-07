class GeneralIntelligenceStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, intelligence, state):

        record = {
            "intelligence": intelligence,
            "state": state,
            "healthy": state == "active"
        }

        self.states.append(record)

        return {
            "status": "general_intelligence_state_updated",
            "state": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "general_intelligence_states_available",
            "states": self.states,
            "count": len(self.states)
        }
