from app.core.security_foundation.gateway.security_gateway import SecurityGateway


gateway = SecurityGateway()

result = gateway.authorize(
    "enterprise_admin",
    "graphics_design",
    "generate",
    "Create AI logo"
)

print(result)

assert result["status"] == "security_gateway_authorized"
assert result["authorized"] is True

print("PASS | Security Integration Gateway")
