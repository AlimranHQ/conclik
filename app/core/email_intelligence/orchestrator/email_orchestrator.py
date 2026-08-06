from app.core.email_intelligence.loader.email_loader import EmailLoader
from app.core.email_intelligence.mailbox.mailbox_manager import MailboxManager
from app.core.email_intelligence.gateway.email_api_gateway import EmailAPIGateway


class EmailOrchestrator:

    def __init__(self):
        self.loader = EmailLoader()
        self.mailbox = MailboxManager()
        self.gateway = EmailAPIGateway()

    def execute(self, user, filename):

        security = self.gateway.execute(
            user,
            "analyze"
        )

        if not security["authorized"]:
            return {
                "status": "email_execution_blocked",
                "security": security
            }

        self.loader.load(filename)
        self.mailbox.open("Inbox")

        return {
            "status": "email_intelligence_ready",
            "email": filename,
            "security": security
        }
