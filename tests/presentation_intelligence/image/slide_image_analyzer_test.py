from app.core.presentation_intelligence.image.slide_image_analyzer import SlideImageAnalyzer

analyzer = SlideImageAnalyzer()

result = analyzer.analyze("company_logo.png")

print(result)

assert result["status"] == "slide_image_analyzed"
assert result["image"] == "company_logo.png"
assert result["resolution"] == "1280x720"

print("PASS | Slide Image Analyzer")
