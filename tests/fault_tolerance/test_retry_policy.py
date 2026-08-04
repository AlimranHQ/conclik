from app.core.fault_tolerance.retry_policy import RetryPolicy


def test_retry_policy():
    policy = RetryPolicy(max_retries=3)

    assert policy.should_retry(0) is True
    assert policy.should_retry(1) is True
    assert policy.should_retry(2) is True
    assert policy.should_retry(3) is False

    task = {
        "task": "deploy_cluster",
        "attempts": 0,
    }

    updated = policy.next_attempt(task)

    assert updated["attempts"] == 1
    assert updated["task"] == "deploy_cluster"

    status = policy.status()

    assert status["max_retries"] == 3

    print("PASS | Retry Policy")


if __name__ == "__main__":
    test_retry_policy()
