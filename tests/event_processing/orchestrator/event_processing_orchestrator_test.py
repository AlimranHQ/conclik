from app.core.event_processing.orchestrator.event_processing_orchestrator import EventProcessingOrchestrator

engine = EventProcessingOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "event_processing_ready"
assert result["processing"]["record"]["processed"] is True

print("PASS | Event Processing Orchestrator Foundation")
