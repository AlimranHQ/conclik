from typing import Any, Dict

from .retry_policy import RetryPolicy
from .failure_detector import FailureDetector


class RecoveryManager:
    def __init__(
        self,
        retry_policy: RetryPolicy,
        failure_detector: FailureDetector,
    ):
        self.retry_policy = retry_policy
        self.failure_detector = failure_detector

    def recover(
        self,
        worker_id: str,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        self.failure_detector.report(worker_id)

        attempts = task.get("attempts", 0)

        if self.retry_policy.should_retry(attempts):
            updated = self.retry_policy.next_attempt(task)

            return {
                "status": "retry",
                "task": updated,
            }

        return {
            "status": "failed",
            "task": task,
        }
