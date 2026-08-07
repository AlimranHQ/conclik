from app.core.runtime_governance.policy.runtime_policy_governance import RuntimePolicyGovernance

engine = RuntimePolicyGovernance()

engine.create_policy(
    "ServiceRuntime",
    "production_only"
)

result = engine.evaluate(
    "ServiceRuntime",
    "production_only"
)

print(result)

assert result["status"] == "governance_policy_evaluated"
assert result["allowed"] is True

print("PASS | Runtime Policy Governance Foundation")
