from app.core.graphics_intelligence.skill.graphics_skill import GraphicsSkill

skill = GraphicsSkill()

print(skill.initialize())

result = skill.describe()

print(result)

assert result["status"] == "graphics_skill_ready"
assert result["skill"] == "graphics_design"

print("PASS | Graphics Skill Core")
