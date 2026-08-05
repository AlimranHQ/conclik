from app.core.knowledge_service.knowledge_service import KnowledgeService

result = KnowledgeService().status()

print(result)

assert result["status"] == "knowledge_service_ready"

print("PASS | Unified Knowledge Service")
