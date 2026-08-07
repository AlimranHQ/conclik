from app.core.security_hardening.permission.permission_manager import PermissionManager

manager = PermissionManager()

manager.assign(
    "KnowledgeAgent",
    "analyze_report"
)

result = manager.check(
    "KnowledgeAgent",
    "analyze_report"
)

print(result)

assert result["status"] == "permission_checked"
assert result["allowed"] is True

print("PASS | Permission Manager Foundation")
