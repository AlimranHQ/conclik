from app.core.security_foundation.core.security_manager import SecurityManager

security = SecurityManager()

result = security.authorize(
    "graphics_design",
    "generate"
)

print(result)

assert result["status"] == "security_check_complete"
assert result["authorized"] is True

print("PASS | Security Core Manager")
