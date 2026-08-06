from app.core.calendar_intelligence.security.calendar_security import CalendarSecurity

security = CalendarSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "calendar_security_checked"
assert result["authorized"] is True

print("PASS | Calendar Security Integration")
