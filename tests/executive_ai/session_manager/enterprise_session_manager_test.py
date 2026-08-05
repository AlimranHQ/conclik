from app.core.executive_ai.session_manager.enterprise_session_manager import EnterpriseSessionManager

result = EnterpriseSessionManager().create_session()

print(result)

assert result["status"] == "session_ready"
assert result["session"]["authenticated"] is True
assert result["session"]["status"] == "active"

print("PASS | Enterprise Session Manager")
