from app.core.unified_intelligence.registry.intelligence_hub_registry import IntelligenceHubRegistry

registry = IntelligenceHubRegistry()

registry.register(
    "EnterpriseUnifiedIntelligence",
    "unified_intelligence"
)

registry.register(
    "EnterpriseIntelligenceCore",
    "core_coordination"
)

result = registry.list_intelligences()

print(result)

assert result["status"] == "intelligences_available"
assert result["count"] == 2

print("PASS | Intelligence Hub Registry Foundation")
