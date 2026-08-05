from app.core.executive_ai.discovery.document_discovery import DocumentDiscovery
from app.core.executive_ai.citation.evidence_citation import EvidenceCitation

documents = DocumentDiscovery().scan()["documents"][:3]

result = EvidenceCitation().build(documents)

print(result)

assert result["status"] == "citations_ready"

print("PASS | Evidence Citation")
