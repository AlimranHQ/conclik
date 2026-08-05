from app.core.executive_ai.brief.multi_document_collector import MultiDocumentCollector

collector = MultiDocumentCollector()

result = collector.collect()

print(result)

assert result["status"] == "collection_ready"
assert len(result["sections"]) == 8

print("PASS | Multi Document Collector")
