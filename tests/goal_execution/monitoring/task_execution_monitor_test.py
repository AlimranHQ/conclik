from app.core.goal_execution.monitoring.task_execution_monitor import TaskExecutionMonitor

monitor = TaskExecutionMonitor()

monitor.update(
    "Analyze Goal",
    "completed"
)

result = monitor.list_executions()

print(result)

assert result["status"] == "task_executions_available"
assert result["executions"][0]["completed"] is True

print("PASS | Task Execution Monitor Foundation")
