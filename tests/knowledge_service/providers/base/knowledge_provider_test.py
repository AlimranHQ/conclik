from app.core.knowledge_service.providers.base.test_provider import TestProvider


provider = TestProvider()

result = provider.get_knowledge(
    "security"
)

print(result)

assert result["status"] == "knowledge_found"

print("PASS | Knowledge Provider Interface")
