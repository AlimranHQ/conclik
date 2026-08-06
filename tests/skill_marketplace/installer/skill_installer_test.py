from app.core.skill_marketplace.installer.skill_installer import SkillInstaller

installer = SkillInstaller()

installer.dependency.register(
    "graphics_design",
    [
        "security_foundation",
        "capability_framework"
    ]
)

result = installer.install("graphics_design")

print(result)

assert result["status"] == "skill_installed"
assert "security_foundation" in result["dependencies"]

print("PASS | Skill Installer")
