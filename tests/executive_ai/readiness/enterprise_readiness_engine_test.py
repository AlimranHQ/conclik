from app.core.executive_ai.readiness.enterprise_readiness_engine import EnterpriseReadinessEngine


result = EnterpriseReadinessEngine().calculate()

print(result)

assert result["status"] == "enterprise_ready"

assert result["score"] >= 90

print("PASS | Enterprise Readiness Engine")
