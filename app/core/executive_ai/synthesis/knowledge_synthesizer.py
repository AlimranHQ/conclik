from app.core.executive_ai.brief.multi_document_collector import MultiDocumentCollector


class KnowledgeSynthesizer:

    def synthesize(self):

        mapping = MultiDocumentCollector().collect()["sections"]

        sections = {}

        for section, documents in mapping.items():

            sections[section] = [
                {
                    "document": document,
                    "status": "referenced"
                }
                for document in documents
            ]

        return {
            "status": "knowledge_synthesized",
            "sections": sections
        }
