from app.core.skill_marketplace.dependency.skill_dependency_manager import SkillDependencyManager

manager = SkillDependencyManager()

manager.register(
    "graphics_design",
    [
        "security_foundation",
        "capability_framework"
    ]
)

result = manager.resolve("graphics_design")

print(result)

assert result["status"] == "dependency_resolved"
assert "security_foundation" in result["dependencies"]
assert "capability_framework" in result["dependencies"]

print("PASS | Skill Dependency Manager")
