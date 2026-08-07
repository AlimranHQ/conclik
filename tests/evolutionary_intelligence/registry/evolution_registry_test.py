from app.core.evolutionary_intelligence.registry.evolution_registry import EvolutionRegistry

registry = EvolutionRegistry()

registry.register(
    "PerformanceEvolution",
    "system_evolution"
)

registry.register(
    "IntelligenceEvolution",
    "ai_evolution"
)

result = registry.list_evolutions()

print(result)

assert result["status"] == "evolutions_available"
assert result["count"] == 2

print("PASS | Evolution Registry Foundation")
