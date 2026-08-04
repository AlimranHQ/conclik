from app.core.security.authentication import AuthenticationManager
from app.core.security.authorization import AuthorizationManager
from app.core.security.permission_manager import PermissionManager
from app.core.security.security_policy import SecurityPolicyManager


class SecurityCoordinator:
    def __init__(self):
        self.authentication = AuthenticationManager()
        self.authorization = AuthorizationManager()
        self.permissions = PermissionManager()
        self.policies = SecurityPolicyManager()

    def authenticate(self, identity: str, credential: str) -> bool:
        return self.authentication.authenticate(
            identity,
            credential
        )

    def has_role(self, identity: str, role: str) -> bool:
        return self.authorization.has_role(
            identity,
            role
        )

    def has_permission(self, identity: str, permission: str) -> bool:
        return self.permissions.has_permission(
            identity,
            permission
        )

    def check_policy(self, name: str):
        return self.policies.get_policy(name)

    def status(self):
        return {
            "authentication": self.authentication.status(),
            "authorization": self.authorization.status(),
            "permissions": self.permissions.status(),
            "policies": self.policies.status(),
        }
