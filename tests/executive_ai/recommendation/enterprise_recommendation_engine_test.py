from app.core.executive_ai.recommendation.enterprise_recommendation_engine import EnterpriseRecommendationEngine


result = EnterpriseRecommendationEngine().recommend()

print(result)

assert result["status"] == "recommendation_ready"

assert result["decision"] == "approve"

assert result["priority"] == "high"

print("PASS | Enterprise Recommendation Engine")
