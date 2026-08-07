from app.core.runtime_governance.manager.runtime_governance_manager import RuntimeGovernanceManager
from app.core.runtime_governance.policy.runtime_policy_governance import RuntimePolicyGovernance
from app.core.runtime_governance.compliance.runtime_compliance_monitor import RuntimeComplianceMonitor


class RuntimeGovernanceOrchestrator:

    def __init__(self):

        self.manager = RuntimeGovernanceManager()
        self.policy = RuntimePolicyGovernance()
        self.compliance = RuntimeComplianceMonitor()


    def govern(self):

        component = self.manager.register(
            "ServiceRuntime",
            "runtime"
        )

        policy = self.policy.create_policy(
            "ServiceRuntime",
            "production_only"
        )

        compliance = self.compliance.check(
            "ServiceRuntime",
            "active"
        )

        return {
            "status": "runtime_governance_ready",
            "component": component,
            "policy": policy,
            "compliance": compliance
        }
