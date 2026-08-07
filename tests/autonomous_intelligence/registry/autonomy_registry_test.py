from app.core.autonomous_intelligence.registry.autonomy_registry import AutonomyRegistry

registry = AutonomyRegistry()

registry.register(
    "EnterpriseDecisionAutonomy",
    "ai_autonomy"
)

registry.register(
    "RuntimeActionAutonomy",
    "runtime_autonomy"
)

result = registry.list_autonomies()

print(result)

assert result["status"] == "autonomies_available"
assert result["count"] == 2

print("PASS | Autonomy Registry Foundation")
