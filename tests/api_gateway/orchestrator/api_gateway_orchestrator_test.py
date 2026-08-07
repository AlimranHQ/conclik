from app.core.api_gateway.orchestrator.api_gateway_orchestrator import APIGatewayOrchestrator

gateway = APIGatewayOrchestrator()

result = gateway.handle(
    "/knowledge",
    "GET",
    "enterprise_token",
    "enterprise_admin"
)

print(result)

assert result["status"] == "api_gateway_ready"
assert result["authentication"]["authorized"] is True
assert result["rate_limit"]["allowed"] is True
assert result["route"]["found"] is True

print("PASS | API Gateway Orchestrator")
