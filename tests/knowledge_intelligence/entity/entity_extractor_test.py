from app.core.knowledge_intelligence.entity.entity_extractor import EntityExtractor

extractor = EntityExtractor()

result = extractor.extract(
    "Enterprise AI meets Dhaka Team"
)

print(result)

assert result["status"] == "entities_extracted"
assert result["count"] == 4

print("PASS | Entity Extractor")
