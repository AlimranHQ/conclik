from app.core.presentation_intelligence.orchestrator.presentation_orchestrator import PresentationOrchestrator

engine = PresentationOrchestrator()

result = engine.execute(
    "enterprise_admin",
    "business_pitch.pptx"
)

print(result)

assert result["status"] == "presentation_intelligence_ready"

print("PASS | Presentation Intelligence Orchestrator")
