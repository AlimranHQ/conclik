from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class ExcelSecurity:

    def __init__(self):
        self.gateway = SecurityGateway()

    def authorize(self, user, action):

        security = self.gateway.authorize(
            user,
            "excel",
            action,
            "Excel Intelligence Request"
        )

        return {
            "status": "excel_security_checked",
            "authorized": security["authorized"],
            "security": security
        }
