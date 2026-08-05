from app.core.security_foundation.monitoring.security_monitor import SecurityMonitor


monitor = SecurityMonitor()

result = monitor.monitor(
    "graphics_skill_execution",
    "low"
)

print(result)

report = monitor.report()

print(report)

assert result["status"] == "monitoring_complete"
assert report["total_events"] == 1

print("PASS | Security Monitoring Foundation")
