class ExecutionStateMonitor:

    def __init__(self):
        self.states = []


    def update(self, execution, state):

        record = {
            "execution": execution,
            "state": state,
            "completed": state == "completed"
        }

        self.states.append(record)

        return {
            "status": "execution_state_updated",
            "record": record,
            "count": len(self.states)
        }


    def list_states(self):

        return {
            "status": "execution_states_available",
            "states": self.states,
            "count": len(self.states)
        }
