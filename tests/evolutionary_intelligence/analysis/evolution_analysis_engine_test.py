from app.core.evolutionary_intelligence.analysis.evolution_analysis_engine import EvolutionAnalysisEngine

engine = EvolutionAnalysisEngine()

engine.analyze(
    "IntelligenceEvolution",
    [
        "Performance",
        "Adaptability",
        "Growth"
    ]
)

result = engine.list_analyses()

print(result)

assert result["status"] == "evolution_analyses_available"
assert result["analyses"][0]["analyzed"] is True

print("PASS | Evolution Analysis Engine Foundation")
