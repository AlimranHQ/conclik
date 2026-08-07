from app.core.cognitive_intelligence.registry.cognitive_registry import CognitiveRegistry

registry = CognitiveRegistry()

registry.register(
    "EnterpriseReasoningEngine",
    "reasoning"
)

registry.register(
    "EnterpriseContextAnalyzer",
    "context_analysis"
)

result = registry.list_components()

print(result)

assert result["status"] == "cognitive_components_available"
assert result["count"] == 2

print("PASS | Cognitive Registry Foundation")
