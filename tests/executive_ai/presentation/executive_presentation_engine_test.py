from app.core.executive_ai.presentation.executive_presentation_engine import ExecutivePresentationEngine


engine = ExecutivePresentationEngine()

result = engine.present(
    "Why should enterprises choose Conclik?"
)

print(result)

assert result["status"] == "presentation_ready"

assert "Security & Privacy" in result["highlights"]

assert "Zero Trust Architecture" in result["trust_points"]

print("PASS | Executive Presentation Engine")
