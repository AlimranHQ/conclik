from app.core.graphics_intelligence.quality_analyzer.design_quality_analyzer import DesignQualityAnalyzer

analyzer = DesignQualityAnalyzer()

result = analyzer.analyze({
    "type": "logo",
    "style": "modern"
})

print(result)

assert result["status"] == "quality_analysis_ready"
assert result["score"] == 100
assert result["evaluation"]["professional"] == 100

print("PASS | Design Quality Analyzer")
