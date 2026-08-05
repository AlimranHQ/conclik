from app.core.executive_ai.api_gateway.enterprise_intelligence_gateway import EnterpriseIntelligenceGateway


gateway = EnterpriseIntelligenceGateway()


result = gateway.request("full_intelligence")

print(result)


assert result["status"] == "api_response_ready"

assert result["intelligence"]["score"] == 100


dashboard = gateway.request("dashboard")

assert dashboard["status"] == "dashboard_ready"


print("PASS | Enterprise Intelligence API Gateway")
