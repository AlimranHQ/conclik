from app.core.executive_ai.registry.document_registry import DocumentRegistry

registry = DocumentRegistry()

print(registry.list_documents())

print(registry.find("security"))

print(registry.find("memory"))

assert registry.list_documents()["total"] >= 14

print("PASS | Dynamic Document Registry")
