from app.core.security_foundation.audit.security_audit import SecurityAudit

audit = SecurityAudit()

result = audit.record(
    "enterprise_admin",
    "graphics_design",
    "generate_logo"
)

print(result)

history = audit.history()

print(history)

assert result["status"] == "audit_recorded"
assert history["total_logs"] == 1

print("PASS | Security Audit Trail")
