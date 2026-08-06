from app.core.knowledge_intelligence.security.knowledge_security import KnowledgeSecurity

security = KnowledgeSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "knowledge_security_checked"
assert result["authorized"] is True

print("PASS | Knowledge Security Integration")
