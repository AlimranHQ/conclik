class RankingEngine:

    def rank(self, results):

        ranked = sorted(
            results,
            key=lambda item: item.get("score", 0),
            reverse=True
        )

        return {
            "status": "ranking_completed",
            "results": ranked,
            "count": len(ranked)
        }
