from app.core.decision_pipeline.memory_bus_decision_pipeline import MemoryBusDecisionPipeline

engine = MemoryBusDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "memory_bus_pipeline_ready"
assert result["memory_bus"]["status"] == "memory_event_published"

print("PASS | Memory Bus Decision Pipeline Integration")
