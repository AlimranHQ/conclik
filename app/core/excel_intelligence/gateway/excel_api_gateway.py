from app.core.excel_intelligence.security.excel_security import ExcelSecurity


class ExcelAPIGateway:

    def __init__(self):
        self.security = ExcelSecurity()

    def execute(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        if not security["authorized"]:
            return {
                "status": "excel_api_blocked",
                "security": security
            }

        return {
            "status": "excel_api_ready",
            "authorized": True,
            "security": security
        }
