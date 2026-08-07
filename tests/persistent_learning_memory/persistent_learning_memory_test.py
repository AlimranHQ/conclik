from app.core.persistent_learning_memory.persistent_learning_memory import PersistentLearningMemory

engine = PersistentLearningMemory()

engine.remember(
    "EnterpriseAGIDecision",
    100,
    "continue_current_strategy"
)

result = engine.recall()

print(result)

assert result["status"] == "persistent_memories_available"
assert result["memories"][0]["stored"] is True

print("PASS | Persistent Learning Memory Foundation")
