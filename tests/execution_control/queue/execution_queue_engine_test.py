from app.core.execution_control.queue.execution_queue_engine import ExecutionQueueEngine

engine = ExecutionQueueEngine()

engine.enqueue(
    "EnterpriseWorkflowExecution",
    "high"
)

engine.enqueue(
    "AgentTaskExecution",
    "normal"
)

result = engine.list_queue()

print(result)

assert result["status"] == "queue_available"
assert result["count"] == 2

print("PASS | Execution Queue Engine Foundation")
