from app.core.executive_ai.trust_adapter.trust_score_adapter import TrustScoreAdapter


result = TrustScoreAdapter().adapt()

print(result)

assert result["status"] == "enterprise_trust_ready"

assert result["validated"] is True

print("PASS | Trust Score Adapter")
