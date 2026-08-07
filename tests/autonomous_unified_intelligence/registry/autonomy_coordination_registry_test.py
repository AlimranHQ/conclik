from app.core.autonomous_unified_intelligence.registry.autonomy_coordination_registry import AutonomyCoordinationRegistry

registry = AutonomyCoordinationRegistry()

registry.register(
    "EnterpriseAutonomousUnifiedIntelligence",
    "autonomous_unified"
)

registry.register(
    "SelfDirectedExecutionCapability",
    "autonomous_execution"
)

result = registry.list_autonomies()

print(result)

assert result["status"] == "autonomies_available"
assert result["count"] == 2

print("PASS | Autonomy Coordination Registry Foundation")
