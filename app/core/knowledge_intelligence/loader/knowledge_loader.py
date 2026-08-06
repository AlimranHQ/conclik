class KnowledgeLoader:

    def __init__(self):
        self.sources = []

    def load(self, source):

        self.sources.append(source)

        return {
            "status": "knowledge_loaded",
            "source": source
        }

    def list(self):

        return {
            "status": "knowledge_loader_ready",
            "sources": self.sources
        }
