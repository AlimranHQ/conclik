from app.core.conscious_intelligence.registry.conscious_registry import ConsciousRegistry

registry = ConsciousRegistry()

registry.register(
    "EnterpriseAwarenessEngine",
    "awareness"
)

registry.register(
    "EnterpriseSelfContext",
    "self_context"
)

result = registry.list_components()

print(result)

assert result["status"] == "conscious_components_available"
assert result["count"] == 2

print("PASS | Conscious Registry Foundation")
