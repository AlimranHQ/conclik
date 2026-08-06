from app.core.knowledge_intelligence.gateway.knowledge_api_gateway import KnowledgeAPIGateway


gateway = KnowledgeAPIGateway()

result = gateway.access(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "knowledge_api_ready"
assert result["authorized"] is True

print("PASS | Knowledge API Gateway")
