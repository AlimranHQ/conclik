from app.core.knowledge_intelligence.relationship.relationship_analyzer import RelationshipAnalyzer

analyzer = RelationshipAnalyzer()

result = analyzer.analyze(
    "Enterprise AI",
    "Dhaka Team",
    "collaborates_with"
)

print(result)

assert result["status"] == "relationship_analyzed"
assert result["connected"] is True

print("PASS | Relationship Analyzer")
