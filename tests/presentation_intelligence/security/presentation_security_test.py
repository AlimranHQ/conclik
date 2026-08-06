from app.core.presentation_intelligence.security.presentation_security import PresentationSecurity

security = PresentationSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "presentation_security_checked"
assert result["authorized"] is True

print("PASS | Presentation Security Integration")
