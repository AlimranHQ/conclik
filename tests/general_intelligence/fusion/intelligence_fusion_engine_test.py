from app.core.general_intelligence.fusion.intelligence_fusion_engine import IntelligenceFusionEngine

engine = IntelligenceFusionEngine()

engine.fuse(
    "EnterpriseAGICore",
    [
        "Cognitive Intelligence",
        "Conscious Intelligence",
        "Self-Aware Intelligence",
        "Reflective Intelligence",
        "Evolutionary Intelligence",
        "Emergent Intelligence",
        "Unified Intelligence",
        "Autonomous Unified Intelligence",
        "Self-Directed Intelligence",
        "Self-Evolving Intelligence",
        "Recursive Intelligence"
    ]
)

result = engine.list_fusions()

print(result)

assert result["status"] == "intelligence_fusions_available"
assert result["fusions"][0]["fused"] is True

print("PASS | Intelligence Fusion Engine Foundation")
