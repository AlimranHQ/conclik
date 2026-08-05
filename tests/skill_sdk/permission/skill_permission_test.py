from app.core.skill_sdk.permission.skill_permission import SkillPermission

perm = SkillPermission()

print(perm.grant("graphics", "generate"))

result = perm.check("graphics", "generate")

print(result)

assert result["status"] == "permission_checked"
assert result["allowed"] is True

print("PASS | Skill Permission")
