from app.core.decision_pipeline.memory_decision_pipeline import MemoryDecisionPipeline

engine = MemoryDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "memory_decision_pipeline_ready"
assert result["memory"]["memory"]["stored"] is True

print("PASS | Memory Decision Pipeline Integration")
