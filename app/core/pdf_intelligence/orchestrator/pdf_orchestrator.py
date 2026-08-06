from app.core.pdf_intelligence.loader.pdf_loader import PDFLoader
from app.core.pdf_intelligence.document.pdf_document_manager import PDFDocumentManager
from app.core.pdf_intelligence.gateway.pdf_api_gateway import PDFAPIGateway


class PDFOrchestrator:

    def __init__(self):
        self.loader = PDFLoader()
        self.document = PDFDocumentManager()
        self.gateway = PDFAPIGateway()

    def execute(self, user, filename):

        security = self.gateway.execute(
            user,
            "analyze"
        )

        if not security["authorized"]:
            return {
                "status": "pdf_execution_blocked",
                "security": security
            }

        self.loader.load(filename)
        self.document.open(filename)

        return {
            "status": "pdf_intelligence_ready",
            "document": filename,
            "security": security
        }
