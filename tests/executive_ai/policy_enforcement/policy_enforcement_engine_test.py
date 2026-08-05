from app.core.executive_ai.policy_enforcement.policy_enforcement_engine import EnterprisePolicyEnforcementEngine

result = EnterprisePolicyEnforcementEngine().enforce({
    "service": "decision",
    "user": "enterprise_admin"
})

print(result)

assert result["status"] == "policy_enforcement_ready"
assert result["allowed"] is True
assert result["governance_score"] == 100

print("PASS | Enterprise Policy Enforcement Engine")
