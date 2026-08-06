from app.core.word_intelligence.loader.word_loader import WordLoader
from app.core.word_intelligence.document.document_manager import DocumentManager
from app.core.word_intelligence.gateway.word_api_gateway import WordAPIGateway


class WordOrchestrator:

    def __init__(self):
        self.loader = WordLoader()
        self.document = DocumentManager()
        self.gateway = WordAPIGateway()

    def execute(self, user, filename):

        security = self.gateway.execute(
            user,
            "analyze"
        )

        if not security["authorized"]:
            return {
                "status": "word_execution_blocked",
                "security": security
            }

        self.loader.load(filename)
        self.document.open(filename)

        return {
            "status": "word_intelligence_ready",
            "document": filename,
            "security": security
        }
