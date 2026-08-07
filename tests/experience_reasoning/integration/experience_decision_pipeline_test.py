from app.core.decision_pipeline.experience_decision_pipeline import ExperienceDecisionPipeline

engine = ExperienceDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "experience_decision_pipeline_ready"
assert result["experience"]["status"] == "experience_recalled"

print("PASS | Experience Decision Pipeline Integration")
