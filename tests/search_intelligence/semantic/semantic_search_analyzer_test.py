from app.core.search_intelligence.semantic.semantic_search_analyzer import SemanticSearchAnalyzer


analyzer = SemanticSearchAnalyzer()

result = analyzer.analyze(
    "Enterprise AI",
    "Enterprise AI Document"
)

print(result)

assert result["status"] == "semantic_analysis_completed"
assert result["score"] == 2

print("PASS | Semantic Search Analyzer")
