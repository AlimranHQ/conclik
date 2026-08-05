from app.core.executive_ai.discovery.document_discovery import DocumentDiscovery

documents = DocumentDiscovery().scan()

print(documents)

assert documents["status"] == "discovery_completed"
assert documents["total"] >= 14

print("PASS | Dynamic Registry Foundation")
