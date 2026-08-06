from app.core.presentation_intelligence.text.slide_text_analyzer import SlideTextAnalyzer

analyzer = SlideTextAnalyzer()

result = analyzer.analyze(
    "Introduction",
    "Welcome to the Enterprise AI Platform"
)

print(result)

assert result["status"] == "slide_text_analyzed"
assert result["words"] == 6
assert result["empty"] is False

print("PASS | Slide Text Analyzer")
