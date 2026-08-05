from app.core.security_foundation.identity.identity_manager import IdentityManager


identity = IdentityManager()

result = identity.authenticate(
    "enterprise_admin"
)

print(result)

assert result["status"] == "identity_verified"
assert result["active"] is True

print("PASS | Identity Access Management Foundation")
