from typing import Any, Dict

from .circuit_breaker import CircuitBreaker
from .dead_letter_queue import DeadLetterQueue
from .failure_detector import FailureDetector
from .recovery_manager import RecoveryManager
from .retry_policy import RetryPolicy


class FaultToleranceCoordinator:
    def __init__(self):
        self.retry_policy = RetryPolicy()
        self.failure_detector = FailureDetector()
        self.recovery_manager = RecoveryManager(
            self.retry_policy,
            self.failure_detector,
        )
        self.circuit_breaker = CircuitBreaker()
        self.dead_letter_queue = DeadLetterQueue()

    def handle_failure(
        self,
        worker_id: str,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        result = self.recovery_manager.recover(worker_id, task)

        if result["status"] == "failed":
            self.circuit_breaker.record_failure(worker_id)
            self.dead_letter_queue.push(task)

        return result

    def status(self) -> Dict[str, Any]:
        return {
            "retry": self.retry_policy.status(),
            "failure": self.failure_detector.status(),
            "circuit": self.circuit_breaker.status(),
            "dead_letter": self.dead_letter_queue.status(),
        }
