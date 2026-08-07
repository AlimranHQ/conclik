from app.core.search_intelligence.security.search_security import SearchSecurity


security = SearchSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "search_security_checked"
assert result["authorized"] is True

print("PASS | Search Security Integration")
