from typing import Optional

from .cluster_registry import ClusterRegistry
from .leader_election import LeaderElection
from .cluster_node import ClusterNode


class FailoverManager:
    def __init__(self, registry: ClusterRegistry):
        self.registry = registry
        self.leader_election = LeaderElection(registry)

    def recover(self) -> Optional[ClusterNode]:
        """
        Re-elect a leader after leader failure or cluster changes.
        """
        return self.leader_election.elect()
