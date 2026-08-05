from app.core.skill_sdk.package.skill_package import SkillPackage

pkg = SkillPackage("graphics")

result = pkg.build()

print(result)

assert result["status"] == "package_ready"
assert result["package"] == "graphics"
assert result["version"] == "1.0"

print("PASS | Skill Package")
