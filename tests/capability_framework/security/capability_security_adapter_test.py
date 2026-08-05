from app.core.capability_framework.security.capability_security_adapter import CapabilitySecurityAdapter


adapter = CapabilitySecurityAdapter()

result = adapter.validate(
    "enterprise_admin",
    "graphics_design",
    "generate"
)

print(result)

assert result["status"] == "capability_security_checked"
assert result["authorized"] is True

print("PASS | Capability Security Adapter")
