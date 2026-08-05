from app.core.security_foundation.policy.security_policy_engine import SecurityPolicyEngine


policy = SecurityPolicyEngine()

result = policy.check(
    "graphics_design",
    "generate"
)

print(result)

assert result["status"] == "policy_check_complete"
assert result["allowed"] is True

print("PASS | Security Policy Engine")
