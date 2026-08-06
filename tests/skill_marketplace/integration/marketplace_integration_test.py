from app.core.skill_marketplace.orchestrator.skill_marketplace_orchestrator import SkillMarketplaceOrchestrator

orchestrator = SkillMarketplaceOrchestrator()

result = orchestrator.deploy(
    "graphics_design",
    "1.0",
    "Conclik",
    [
        "logo_design",
        "thumbnail_design",
        "banner_design"
    ],
    [
        "security_foundation",
        "capability_framework"
    ]
)

registry = orchestrator.registry.list()
latest = orchestrator.version.latest("graphics_design")
deps = orchestrator.dependency.resolve("graphics_design")
installed = orchestrator.installer.list()
activation = orchestrator.activation.status("graphics_design")

print({
    "deployment": result,
    "registry": registry,
    "version": latest,
    "dependencies": deps,
    "installed": installed,
    "activation": activation
})

assert result["status"] == "marketplace_deployment_complete"
assert registry["total"] == 1
assert latest["latest"] == "1.0"
assert "security_foundation" in deps["dependencies"]
assert "graphics_design" in installed["installed"]
assert activation["active"] is True

print("PASS | Marketplace End-to-End Integration")
