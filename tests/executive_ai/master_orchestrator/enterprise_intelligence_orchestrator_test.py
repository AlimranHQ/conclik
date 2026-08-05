from app.core.executive_ai.master_orchestrator.enterprise_intelligence_orchestrator import EnterpriseIntelligenceOrchestrator


result = EnterpriseIntelligenceOrchestrator().run()

print(result)

assert result["status"] == "enterprise_intelligence_complete"

assert result["score"] == 100

assert result["decision"]["decision"] == "approve"

print("PASS | Enterprise Intelligence Master Orchestrator")
