from app.core.graphics_intelligence.orchestrator.graphics_orchestrator import GraphicsOrchestrator

orchestrator = GraphicsOrchestrator()

result = orchestrator.execute("Create Conclik brand logo")

print(result)

assert result["status"] == "graphics_orchestration_complete"
assert result["pipeline"]["status"] == "graphics_api_ready"

print("PASS | Graphics Intelligence Orchestrator")
