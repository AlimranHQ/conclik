from app.core.excel_intelligence.security.excel_security import ExcelSecurity

security = ExcelSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "excel_security_checked"
assert result["authorized"] is True

print("PASS | Excel Security Integration")
