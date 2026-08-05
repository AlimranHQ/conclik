from app.core.capability_framework.loader.skill_loader import SkillLoader

loader = SkillLoader()

loader.load("excel")

result = loader.runtime()

print(result)

assert result["status"] == "skill_loader_ready"
assert "excel" in result["capabilities"]["capabilities"]

print("PASS | Skill Loader")
