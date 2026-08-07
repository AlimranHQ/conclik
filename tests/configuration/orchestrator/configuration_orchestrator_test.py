from app.core.configuration.orchestrator.configuration_orchestrator import ConfigurationOrchestrator

orchestrator = ConfigurationOrchestrator()

result = orchestrator.initialize()

print(result)

assert result["status"] == "configuration_ready"
assert result["configuration"]["status"] == "configuration_saved"
assert result["secret"]["status"] == "secret_stored"
assert result["environment"]["status"] == "profile_created"

print("PASS | Configuration Orchestrator Foundation")
