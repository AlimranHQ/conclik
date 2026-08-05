from app.core.executive_ai.registry.document_registry import DocumentRegistry
from app.core.executive_ai.validator.document_validator import DocumentValidator

registry = DocumentRegistry()
validator = DocumentValidator()

doc = registry.find("security")["document"]

print(validator.validate(doc))

print("PASS | Document Validator")
