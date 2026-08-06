class WordLoader:

    def __init__(self):
        self.loaded_documents = []

    def load(self, filename):

        self.loaded_documents.append(filename)

        return {
            "status": "word_loaded",
            "document": filename
        }

    def list(self):

        return {
            "status": "word_loader_ready",
            "documents": self.loaded_documents
        }
