from app.core.api_gateway.router.request_router import RequestRouter

router = RequestRouter()

result = router.route("/knowledge")

print(result)

assert result["status"] == "request_routed"
assert result["found"] is True
assert result["service"] == "KnowledgeService"

print("PASS | Request Router")
