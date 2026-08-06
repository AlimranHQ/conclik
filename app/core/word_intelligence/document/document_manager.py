class DocumentManager:

    def __init__(self):
        self.documents = {}

    def open(self, filename):

        self.documents[filename] = {
            "name": filename,
            "paragraphs": []
        }

        return {
            "status": "document_opened",
            "document": filename
        }

    def add_paragraph(self, filename, text):

        if filename in self.documents:
            self.documents[filename]["paragraphs"].append(text)

        return {
            "status": "paragraph_added"
        }

    def info(self, filename):

        return {
            "status": "document_ready",
            "document": self.documents.get(filename)
        }
