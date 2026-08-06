from app.core.presentation_intelligence.loader.presentation_loader import PresentationLoader

loader = PresentationLoader()

loader.load("business_pitch.pptx")

result = loader.list()

print(result)

assert result["status"] == "presentation_loader_ready"
assert "business_pitch.pptx" in result["files"]

print("PASS | Presentation Loader Foundation")
