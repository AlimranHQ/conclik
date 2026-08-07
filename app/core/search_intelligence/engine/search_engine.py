class SearchEngine:

    def __init__(self):
        self.documents = []

    def index(self, document):

        self.documents.append(document)

        return {
            "status": "document_indexed",
            "document": document
        }

    def search(self, keyword):

        results = []

        for document in self.documents:
            if keyword.lower() in document.lower():
                results.append(document)

        return {
            "status": "search_completed",
            "keyword": keyword,
            "results": results,
            "count": len(results)
        }
