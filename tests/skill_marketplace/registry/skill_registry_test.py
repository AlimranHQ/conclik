from app.core.skill_marketplace.registry.skill_registry import SkillRegistry

registry = SkillRegistry()

registry.register(
    "graphics_design",
    "1.0",
    "Conclik",
    [
        "logo_design",
        "thumbnail_design",
        "banner_design"
    ]
)

result = registry.list()

print(result)

assert result["status"] == "registry_ready"
assert result["total"] == 1
assert "graphics_design" in result["skills"]

print("PASS | Skill Marketplace Registry")
