from app.core.word_intelligence.image.image_analyzer import ImageAnalyzer

analyzer = ImageAnalyzer()

result = analyzer.analyze(
    "company_logo.png",
    1024,
    768
)

print(result)

assert result["status"] == "image_analyzed"
assert result["resolution"] == "1024x768"

print("PASS | Image Analyzer Foundation")
