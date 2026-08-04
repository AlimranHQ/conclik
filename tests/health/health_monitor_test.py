from app.core.health.health_monitor import health_monitor


print("=== Health Monitor Test ===")


result = health_monitor.check(
    "Conclik Runtime",
    "healthy",
    {
        "version": "10.34",
        "contract": "active",
    },
)

print(result)

assert result["status"] == "health_checked"
assert result["health"]["component"] == "Conclik Runtime"
assert result["health"]["status"] == "healthy"

print("PASS | Health Monitor working")
