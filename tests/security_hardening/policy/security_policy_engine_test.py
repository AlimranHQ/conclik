from app.core.security_hardening.policy.security_policy_engine import SecurityPolicyEngine

engine = SecurityPolicyEngine()

engine.create_policy(
    "admin",
    "Enterprise AI Report",
    "analyze"
)

result = engine.evaluate(
    "admin",
    "Enterprise AI Report",
    "analyze"
)

print(result)

assert result["status"] == "policy_evaluated"
assert result["allowed"] is True

print("PASS | Security Policy Engine Foundation")
