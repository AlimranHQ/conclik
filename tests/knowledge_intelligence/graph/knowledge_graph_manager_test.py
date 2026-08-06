from app.core.knowledge_intelligence.graph.knowledge_graph_manager import KnowledgeGraphManager

graph = KnowledgeGraphManager()

graph.add_node("Enterprise AI")

result = graph.graph()

print(result)

assert result["status"] == "knowledge_graph_ready"
assert result["count"] == 1

print("PASS | Knowledge Graph Manager")
