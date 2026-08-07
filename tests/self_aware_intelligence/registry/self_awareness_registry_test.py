from app.core.self_aware_intelligence.registry.self_awareness_registry import SelfAwarenessRegistry

registry = SelfAwarenessRegistry()

registry.register(
    "EnterpriseReasoningCapability",
    "reasoning"
)

registry.register(
    "EnterpriseLearningCapability",
    "learning"
)

result = registry.list_capabilities()

print(result)

assert result["status"] == "self_capabilities_available"
assert result["count"] == 2

print("PASS | Self Awareness Registry Foundation")
