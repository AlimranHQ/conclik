class RuntimePolicyGovernance:

    def __init__(self):
        self.policies = []

    def create_policy(self, component, rule):

        policy = {
            "component": component,
            "rule": rule
        }

        self.policies.append(policy)

        return {
            "status": "governance_policy_created",
            "policy": policy,
            "count": len(self.policies)
        }


    def evaluate(self, component, rule):

        allowed = False

        for policy in self.policies:

            if (
                policy["component"] == component
                and policy["rule"] == rule
            ):
                allowed = True

        return {
            "status": "governance_policy_evaluated",
            "component": component,
            "rule": rule,
            "allowed": allowed
        }
