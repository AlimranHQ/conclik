from app.core.trust.presentation.presentation_engine import PresentationEngine

engine = PresentationEngine()

print(engine.answer("why"))
print(engine.answer("security"))
print(engine.answer("integration"))

print("PASS | Presentation Engine")
