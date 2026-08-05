from app.core.executive_ai.discovery.document_discovery import DocumentDiscovery

engine = DocumentDiscovery()

result = engine.scan()

print(result)

assert result["status"] == "discovery_completed"
assert result["total"] > 0

print("PASS | Document Discovery")
