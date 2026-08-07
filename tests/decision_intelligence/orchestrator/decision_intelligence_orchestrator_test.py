from app.core.decision_intelligence.orchestrator.decision_intelligence_orchestrator import DecisionIntelligenceOrchestrator

engine = DecisionIntelligenceOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "decision_intelligence_ready"
assert result["outcome"]["outcome"]["successful"] is True

print("PASS | Decision Intelligence Orchestrator Foundation")
