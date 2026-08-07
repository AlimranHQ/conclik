from app.core.search_intelligence.ranking.ranking_engine import RankingEngine


engine = RankingEngine()

result = engine.rank([
    {
        "document": "Enterprise AI Report",
        "score": 5
    },
    {
        "document": "General Report",
        "score": 2
    }
])

print(result)

assert result["status"] == "ranking_completed"
assert result["results"][0]["score"] == 5

print("PASS | Search Ranking Engine")
