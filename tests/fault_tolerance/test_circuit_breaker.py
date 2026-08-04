from app.core.fault_tolerance.circuit_breaker import CircuitBreaker


def test_circuit_breaker():
    breaker = CircuitBreaker(threshold=3)

    assert breaker.is_open("worker-1") is False

    breaker.record_failure("worker-1")
    breaker.record_failure("worker-1")

    assert breaker.is_open("worker-1") is False

    result = breaker.record_failure("worker-1")

    assert result["open"] is True
    assert breaker.is_open("worker-1") is True

    breaker.reset("worker-1")

    assert breaker.is_open("worker-1") is False

    status = breaker.status()

    assert status["tracked"] == 1
    assert status["open_circuits"] == 0

    print("PASS | Circuit Breaker")


if __name__ == "__main__":
    test_circuit_breaker()
