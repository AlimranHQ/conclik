from app.core.skill_marketplace.versioning.skill_version_manager import SkillVersionManager

manager = SkillVersionManager()

manager.register("graphics_design", "1.0")
manager.register("graphics_design", "1.1")

result = manager.latest("graphics_design")

print(result)

assert result["status"] == "latest_version_ready"
assert result["latest"] == "1.1"

print("PASS | Skill Version Manager")
