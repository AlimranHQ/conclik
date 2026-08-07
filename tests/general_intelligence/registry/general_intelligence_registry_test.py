from app.core.general_intelligence.registry.general_intelligence_registry import GeneralIntelligenceRegistry

registry = GeneralIntelligenceRegistry()

registry.register(
    "EnterpriseGeneralIntelligence",
    "general_intelligence"
)

registry.register(
    "EnterpriseAGICore",
    "agi_core"
)

result = registry.list_intelligences()

print(result)

assert result["status"] == "general_intelligences_available"
assert result["count"] == 2

print("PASS | General Intelligence Registry Foundation")
