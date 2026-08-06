from app.core.presentation_intelligence.summary.presentation_summary import PresentationSummary

engine = PresentationSummary()

result = engine.generate(
    "business_pitch.pptx",
    12
)

print(result)

assert result["status"] == "presentation_summary_generated"
assert result["ai"] is True
assert result["slides"] == 12

print("PASS | AI Presentation Summary")
