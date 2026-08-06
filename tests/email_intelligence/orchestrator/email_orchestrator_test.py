from app.core.email_intelligence.orchestrator.email_orchestrator import EmailOrchestrator

engine = EmailOrchestrator()

result = engine.execute(
    "enterprise_admin",
    "enterprise_mail.eml"
)

print(result)

assert result["status"] == "email_intelligence_ready"

print("PASS | Email Intelligence Orchestrator")
