from app.core.word_intelligence.paragraph.paragraph_analyzer import ParagraphAnalyzer

analyzer = ParagraphAnalyzer()

result = analyzer.analyze(
    "Executive Summary for Enterprise AI Platform."
)

print(result)

assert result["status"] == "paragraph_analyzed"
assert result["words"] == 6
assert result["empty"] is False

print("PASS | Paragraph Analyzer")
