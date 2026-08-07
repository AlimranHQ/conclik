from app.core.search_intelligence.gateway.search_api_gateway import SearchAPIGateway


gateway = SearchAPIGateway()

result = gateway.access(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "search_api_ready"
assert result["authorized"] is True

print("PASS | Search API Gateway")
