from app.core.executive_ai.ranking.evidence_ranker import EvidenceRanker

documents = [

    {"name": "security", "score": 91},

    {"name": "architecture", "score": 75},

    {"name": "memory", "score": 84}

]

result = EvidenceRanker().rank(documents)

print(result)

assert result["documents"][0]["name"] == "security"

print("PASS | Evidence Ranker")
