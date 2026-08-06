from app.core.knowledge_intelligence.orchestrator.knowledge_orchestrator import KnowledgeOrchestrator


orchestrator = KnowledgeOrchestrator()

result = orchestrator.run(
    "enterprise_knowledge_base"
)

print(result)

assert result["status"] == "knowledge_intelligence_ready"
assert result["security"]["authorized"] is True

print("PASS | Knowledge Intelligence Orchestrator")
