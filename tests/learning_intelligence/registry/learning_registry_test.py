from app.core.learning_intelligence.registry.learning_registry import LearningRegistry

registry = LearningRegistry()

registry.register(
    "EnterpriseKnowledgeLearning",
    "ai_learning"
)

registry.register(
    "WorkflowOptimizationLearning",
    "runtime_learning"
)

result = registry.list_learning()

print(result)

assert result["status"] == "learning_items_available"
assert result["count"] == 2

print("PASS | Learning Registry Foundation")
