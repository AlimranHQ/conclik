from app.core.knowledge_intelligence.loader.knowledge_loader import KnowledgeLoader

loader = KnowledgeLoader()

loader.load("enterprise_knowledge_base")

result = loader.list()

print(result)

assert result["status"] == "knowledge_loader_ready"
assert "enterprise_knowledge_base" in result["sources"]

print("PASS | Knowledge Loader Foundation")
