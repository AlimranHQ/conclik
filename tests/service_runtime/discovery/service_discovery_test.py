from app.core.service_runtime.discovery.service_discovery import ServiceDiscovery

discovery = ServiceDiscovery()

result = discovery.discover(
    "KnowledgeService"
)

print(result)

assert result["status"] == "service_discovered"
assert result["available"] is True

print("PASS | Service Discovery Foundation")
