class EvidenceRanker:

    def rank(self, documents):

        ranked = sorted(
            documents,
            key=lambda d: d.get("score", 0),
            reverse=True
        )

        return {
            "status": "ranking_completed",
            "total": len(ranked),
            "documents": ranked
        }
