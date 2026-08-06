from app.core.pdf_intelligence.security.pdf_security import PDFSecurity


class PDFAPIGateway:

    def __init__(self):
        self.security = PDFSecurity()

    def execute(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        if not security["authorized"]:
            return {
                "status": "pdf_api_blocked",
                "security": security
            }

        return {
            "status": "pdf_api_ready",
            "authorized": True,
            "security": security
        }
