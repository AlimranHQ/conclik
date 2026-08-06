from app.core.word_intelligence.gateway.word_api_gateway import WordAPIGateway

gateway = WordAPIGateway()

result = gateway.execute(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "word_api_ready"
assert result["authorized"] is True

print("PASS | Word API Gateway")
