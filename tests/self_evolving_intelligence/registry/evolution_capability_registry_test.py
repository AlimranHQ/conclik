from app.core.self_evolving_intelligence.registry.evolution_capability_registry import EvolutionCapabilityRegistry

registry = EvolutionCapabilityRegistry()

registry.register(
    "EnterpriseSelfEvolvingIntelligence",
    "self_evolving"
)

registry.register(
    "ArchitectureEvolutionCapability",
    "system_evolution"
)

result = registry.list_capabilities()

print(result)

assert result["status"] == "evolution_capabilities_available"
assert result["count"] == 2

print("PASS | Evolution Capability Registry Foundation")
