from app.core.search_intelligence.engine.search_engine import SearchEngine


engine = SearchEngine()

engine.index("Enterprise AI Document")
engine.index("Financial Report")

result = engine.search("Enterprise")

print(result)

assert result["status"] == "search_completed"
assert result["count"] == 1

print("PASS | Search Engine Core")
