from app.core.skill_sdk.manifest.skill_manifest import SkillManifest

manifest = SkillManifest("graphics", "1.0")

result = manifest.export()

print(result)

assert result["status"] == "manifest_ready"
assert result["name"] == "graphics"
assert result["version"] == "1.0"

print("PASS | Skill Manifest")
