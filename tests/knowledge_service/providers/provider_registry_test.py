from app.core.knowledge_service.providers.provider_registry import ProviderRegistry

result = ProviderRegistry().providers()

print(result)

assert "architecture" in result
assert "security" in result
assert "deployment" in result

print("PASS | Provider Registry")
