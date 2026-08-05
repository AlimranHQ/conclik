from app.core.trust.trust_score_engine import TrustScoreEngine


def test_trust_score():

    engine = TrustScoreEngine()

    result = engine.calculate({
        "runtime": "healthy",
        "security": "secure",
        "recovery_events": 0
    })

    print(result)

    assert result["status"] == "trust_calculated"
    assert result["score"] == 100


if __name__ == "__main__":
    test_trust_score()
    print("PASS | Trust Score Engine")
