class PDFDocumentManager:

    def __init__(self):
        self.documents = {}

    def open(self, filename):

        self.documents[filename] = {
            "name": filename,
            "pages": 0
        }

        return {
            "status": "pdf_document_opened",
            "document": filename
        }

    def set_pages(self, filename, pages):

        if filename in self.documents:
            self.documents[filename]["pages"] = pages

        return {
            "status": "pages_updated"
        }

    def info(self, filename):

        return {
            "status": "pdf_document_ready",
            "document": self.documents.get(filename)
        }
