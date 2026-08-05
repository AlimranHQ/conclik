from app.core.executive_ai.decision.enterprise_decision_engine import EnterpriseDecisionEngine


result = EnterpriseDecisionEngine().decide()

print(result)

assert result["status"] == "decision_ready"

assert result["decision"] == "approve"

assert result["confidence"] == 100

print("PASS | Enterprise Decision Intelligence Engine")
