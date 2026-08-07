from app.core.recursive_intelligence.registry.recursive_capability_registry import RecursiveCapabilityRegistry


registry = RecursiveCapabilityRegistry()


registry.register(
    "EnterpriseRecursiveIntelligence",
    "recursive_intelligence"
)


registry.register(
    "SelfRecursiveImprovementCapability",
    "recursive_improvement"
)


result = registry.list_capabilities()

print(result)

assert result["status"] == "recursive_capabilities_available"
assert result["count"] == 2

print("PASS | Recursive Capability Registry Foundation")
