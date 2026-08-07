from app.core.service_runtime.health.service_health_monitor import ServiceHealthMonitor

monitor = ServiceHealthMonitor()

result = monitor.check(
    "KnowledgeService"
)

print(result)

assert result["status"] == "health_checked"
assert result["healthy"] is True

print("PASS | Service Health Monitor Foundation")
