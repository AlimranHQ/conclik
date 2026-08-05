class EvidenceCitation:

    def build(self, documents):

        citations = []

        for document in documents:

            citations.append({

                "title": document.get("name", ""),

                "file": document.get("file", "")

            })

        return {

            "status": "citations_ready",

            "total": len(citations),

            "citations": citations

        }
