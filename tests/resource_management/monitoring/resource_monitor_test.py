from app.core.resource_management.monitoring.resource_monitor import ResourceMonitor

monitor = ResourceMonitor()

monitor.monitor(
    "KnowledgeService",
    "active"
)

result = monitor.list_records()

print(result)

assert result["status"] == "resource_monitoring_available"
assert result["records"][0]["healthy"] is True

print("PASS | Resource Monitoring Foundation")
