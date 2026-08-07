from app.core.adaptive_intelligence.registry.adaptation_registry import AdaptationRegistry

registry = AdaptationRegistry()

registry.register(
    "LearningOptimizationAdaptation",
    "ai_adaptation"
)

registry.register(
    "RuntimeStrategyAdaptation",
    "runtime_adaptation"
)

result = registry.list_adaptations()

print(result)

assert result["status"] == "adaptations_available"
assert result["count"] == 2

print("PASS | Adaptation Registry Foundation")
