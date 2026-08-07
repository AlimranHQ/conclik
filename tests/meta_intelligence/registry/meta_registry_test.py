from app.core.meta_intelligence.registry.meta_registry import MetaRegistry

registry = MetaRegistry()

registry.register(
    "EnterpriseDecisionIntelligence",
    "decision"
)

registry.register(
    "EnterpriseLearningIntelligence",
    "learning"
)

result = registry.list_intelligences()

print(result)

assert result["status"] == "meta_intelligences_available"
assert result["count"] == 2

print("PASS | Meta Registry Foundation")
