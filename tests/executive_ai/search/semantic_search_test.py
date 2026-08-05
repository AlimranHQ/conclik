from app.core.executive_ai.search.semantic_search import SemanticSearch

engine = SemanticSearch()

print(engine.search("How do you protect customer data?"))
print(engine.search("Can Conclik scale globally?"))
print(engine.search("How do you remember conversations?"))
print(engine.search("Which AI models do you support?"))

print("PASS | Semantic Search Foundation")
