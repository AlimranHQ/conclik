class SemanticSearchAnalyzer:

    def analyze(self, query, document):

        query_words = set(query.lower().split())
        document_words = set(document.lower().split())

        matched = query_words.intersection(document_words)

        score = len(matched)

        return {
            "status": "semantic_analysis_completed",
            "query": query,
            "document": document,
            "score": score,
            "matched_terms": list(matched)
        }
