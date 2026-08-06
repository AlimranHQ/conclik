from app.core.word_intelligence.security.word_security import WordSecurity

security = WordSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "word_security_checked"
assert result["authorized"] is True

print("PASS | Word Security Integration")
