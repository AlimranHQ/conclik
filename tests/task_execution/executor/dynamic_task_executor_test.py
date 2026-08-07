from app.core.task_execution.executor.dynamic_task_executor import DynamicTaskExecutor

executor = DynamicTaskExecutor()

executor.execute(
    "EnterpriseAutonomousExecution",
    "Analyze Goal"
)

result = executor.list_executions()

print(result)

assert result["status"] == "executions_available"
assert result["executions"][0]["status"] == "completed"

print("PASS | Dynamic Task Executor Foundation")
