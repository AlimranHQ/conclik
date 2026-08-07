from app.core.security_hardening.access.access_control_manager import AccessControlManager

access = AccessControlManager()

access.grant(
    "enterprise_admin",
    "Enterprise AI Report",
    "analyze"
)

result = access.check(
    "enterprise_admin",
    "Enterprise AI Report",
    "analyze"
)

print(result)

assert result["status"] == "access_checked"
assert result["allowed"] is True

print("PASS | Access Control Foundation")
