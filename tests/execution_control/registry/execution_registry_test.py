from app.core.execution_control.registry.execution_registry import ExecutionRegistry

registry = ExecutionRegistry()

registry.register(
    "EnterpriseWorkflowExecution",
    "workflow"
)

registry.register(
    "AgentTaskExecution",
    "agent"
)

result = registry.list_executions()

print(result)

assert result["status"] == "executions_available"
assert result["count"] == 2

print("PASS | Execution Registry Foundation")
