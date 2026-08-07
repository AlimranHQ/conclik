from app.core.execution_control.monitoring.execution_state_monitor import ExecutionStateMonitor

monitor = ExecutionStateMonitor()

monitor.update(
    "EnterpriseWorkflowExecution",
    "completed"
)

result = monitor.list_states()

print(result)

assert result["status"] == "execution_states_available"
assert result["states"][0]["completed"] is True

print("PASS | Execution State Monitor Foundation")
