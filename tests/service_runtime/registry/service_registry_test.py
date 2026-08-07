from app.core.service_runtime.registry.service_registry import ServiceRegistry

registry = ServiceRegistry()

registry.register(
    "KnowledgeService",
    "1.0"
)

result = registry.list_services()

print(result)

assert result["status"] == "services_available"
assert result["count"] == 1

print("PASS | Service Registry Foundation")
