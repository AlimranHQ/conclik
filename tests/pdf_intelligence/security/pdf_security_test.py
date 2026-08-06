from app.core.pdf_intelligence.security.pdf_security import PDFSecurity

security = PDFSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "pdf_security_checked"
assert result["authorized"] is True

print("PASS | PDF Security Integration")
