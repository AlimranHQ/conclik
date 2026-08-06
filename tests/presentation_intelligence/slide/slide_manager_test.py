from app.core.presentation_intelligence.slide.slide_manager import SlideManager

manager = SlideManager()

manager.open("business_pitch.pptx")
manager.add_slide("business_pitch.pptx", "Introduction")

result = manager.info("business_pitch.pptx")

print(result)

assert result["status"] == "slide_manager_ready"
assert "Introduction" in result["presentation"]["slides"]

print("PASS | Slide Manager")
