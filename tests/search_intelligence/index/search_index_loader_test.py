from app.core.search_intelligence.index.search_index_loader import SearchIndexLoader


loader = SearchIndexLoader()

loader.add("Enterprise AI Document")

result = loader.load()

print(result)

assert result["status"] == "search_index_ready"
assert result["count"] == 1

print("PASS | Search Index Loader Foundation")
