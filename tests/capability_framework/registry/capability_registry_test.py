from app.core.capability_framework.registry.capability_registry import CapabilityRegistry

registry = CapabilityRegistry()

result = registry.status()

print(result)

assert result["status"] == "capability_registry_ready"
assert "enterprise_intelligence" in result["capabilities"]

print("PASS | Capability Registry")
