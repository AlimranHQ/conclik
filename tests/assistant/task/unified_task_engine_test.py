from app.core.assistant.task.unified_task_engine import UnifiedTaskEngine

engine = UnifiedTaskEngine()

result = engine.execute(
    "knowledge",
    "analyze"
)

print(result)

assert result["status"] == "task_executed"
assert result["success"] is True

print("PASS | Unified Task Engine")
