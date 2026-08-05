from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class CapabilitySecurityAdapter:

    def __init__(self):
        self.gateway = SecurityGateway()


    def validate(self, user, capability, action):

        result = self.gateway.authorize(
            user,
            capability,
            action,
            f"{action} capability execution"
        )

        return {
            "status": "capability_security_checked",
            "capability": capability,
            "authorized": result.get("authorized", False),
            "security": result
        }
