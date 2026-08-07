class SecurityPolicyEngine:

    def __init__(self):
        self.policies = []

    def create_policy(self, role, resource, action):

        policy = {
            "role": role,
            "resource": resource,
            "action": action
        }

        self.policies.append(policy)

        return {
            "status": "policy_created",
            "policy": policy,
            "count": len(self.policies)
        }


    def evaluate(self, role, resource, action):

        allowed = False

        for policy in self.policies:

            if (
                policy["role"] == role
                and policy["resource"] == resource
                and policy["action"] == action
            ):
                allowed = True

        return {
            "status": "policy_evaluated",
            "role": role,
            "resource": resource,
            "action": action,
            "allowed": allowed
        }
