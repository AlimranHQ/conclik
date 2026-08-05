from app.core.executive_ai.discovery.document_discovery import DocumentDiscovery


class DocumentRegistry:

    def __init__(self):

        self.discovery = DocumentDiscovery()

        self.documents = self.discovery.scan()["documents"]

    def list_documents(self):

        return {
            "status": "registry_ready",
            "total": len(self.documents),
            "documents": self.documents
        }

    def find(self, keyword):

        keyword = keyword.lower()

        for document in self.documents:

            if keyword in document["name"].lower():

                return {
                    "status": "document_found",
                    "document": document
                }

        return {
            "status": "document_not_found",
            "keyword": keyword
        }
