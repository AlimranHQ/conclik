from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class PDFSecurity:

    def __init__(self):
        self.gateway = SecurityGateway()

    def authorize(self, user, action):

        security = self.gateway.authorize(
            user,
            "pdf",
            action,
            "PDF Intelligence Request"
        )

        return {
            "status": "pdf_security_checked",
            "authorized": security["authorized"],
            "security": security
        }
