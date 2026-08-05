from app.core.trust.demo.demo_engine import EnterpriseDemoEngine


def test_demo():

    engine = EnterpriseDemoEngine()

    result = engine.present()

    print(result)

    assert result["status"] == "demo_ready"
    assert result["platform"] == "Conclik AI OS"


if __name__ == "__main__":
    test_demo()
    print("PASS | Enterprise Demo Engine")
