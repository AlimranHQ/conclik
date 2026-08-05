from app.core.executive_ai.governance.governance_engine import EnterpriseGovernanceEngine


class EnterprisePolicyEnforcementEngine:

    def enforce(self, request):

        governance = EnterpriseGovernanceEngine().evaluate(request)

        allowed = governance["approval"] == "required"

        return {
            "status": "policy_enforcement_ready",
            "allowed": allowed,
            "governance_score": governance["governance_score"],
            "policy": governance["policy"]
        }
