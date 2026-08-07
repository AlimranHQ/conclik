from app.core.api_gateway.rate_limit.rate_limiter import RateLimiter

limiter = RateLimiter()

result = limiter.check("enterprise_admin")

print(result)

assert result["status"] == "rate_limit_checked"
assert result["allowed"] is True

print("PASS | Rate Limiter")
