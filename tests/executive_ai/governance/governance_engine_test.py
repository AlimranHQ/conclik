from app.core.executive_ai.governance.governance_engine import EnterpriseGovernanceEngine


result = EnterpriseGovernanceEngine().evaluate({

    "service": "decision",

    "user": "enterprise_admin"

})


print(result)


assert result["status"] == "governance_ready"

assert result["governance_score"] == 100

assert result["approval"] == "required"


print("PASS | Enterprise Governance Engine")
