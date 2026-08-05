from app.core.capability_framework.security.capability_security_adapter import CapabilitySecurityAdapter


class CapabilityManager:

    def __init__(self):
        self._capabilities = []
        self.security = CapabilitySecurityAdapter()


    def enable(self, capability, user="enterprise_admin"):

        action = "read"

        if capability == "graphics_design":
            action = "generate"

        security = self.security.validate(
            user,
            capability,
            action
        )

        if not security["authorized"]:
            return {
                "status": "capability_blocked",
                "security": security
            }


        if capability not in self._capabilities:
            self._capabilities.append(capability)


        return {
            "status": "capability_enabled",
            "capability": capability,
            "security": security
        }


    def capabilities(self):

        return self._capabilities


    def list(self):

        return {
            "capabilities": self._capabilities
        }


    # Backward Compatible API
    def health(self):

        return {
            "status": "capability_manager_ready",
            "registry": {
                "capabilities": self._capabilities
            }
        }
