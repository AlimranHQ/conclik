from app.core.runtime_governance.manager.runtime_governance_manager import RuntimeGovernanceManager

manager = RuntimeGovernanceManager()

manager.register(
    "ServiceRuntime",
    "runtime"
)

manager.register(
    "PluginRuntime",
    "plugin"
)

result = manager.list_components()

print(result)

assert result["status"] == "governed_components_available"
assert result["count"] == 2

print("PASS | Runtime Governance Manager Foundation")
