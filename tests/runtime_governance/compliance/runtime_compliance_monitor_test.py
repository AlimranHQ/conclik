from app.core.runtime_governance.compliance.runtime_compliance_monitor import RuntimeComplianceMonitor

monitor = RuntimeComplianceMonitor()

monitor.check(
    "ServiceRuntime",
    "active"
)

result = monitor.list_records()

print(result)

assert result["status"] == "compliance_records_available"
assert result["records"][0]["compliant"] is True

print("PASS | Runtime Compliance Monitor Foundation")
