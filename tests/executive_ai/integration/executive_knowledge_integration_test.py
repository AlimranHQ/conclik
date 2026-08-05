from app.core.executive_ai.integration.executive_knowledge_integration import ExecutiveKnowledgeIntegration


engine = ExecutiveKnowledgeIntegration()

result = engine.integrate(
    "Why should enterprises choose Conclik?"
)

print(result)

assert result["status"] == "integration_ready"

assert "knowledge_service" in result

assert "synthesis" in result

print("PASS | Executive Knowledge Integration Engine")
