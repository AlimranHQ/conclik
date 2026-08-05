from app.core.executive_ai.dashboard.enterprise_intelligence_dashboard import EnterpriseIntelligenceDashboard


result = EnterpriseIntelligenceDashboard().generate()

print(result)

assert result["status"] == "dashboard_ready"

assert "enterprise_readiness" in result

assert "trust" in result

assert "evaluation" in result

print("PASS | Enterprise Intelligence Dashboard")
