from .cluster_node import ClusterNode
from .cluster_registry import ClusterRegistry
from .health_monitor import HealthMonitor
from .leader_election import LeaderElection
from .failover_manager import FailoverManager
from .cluster_state import ClusterState
from .cluster_metrics import ClusterMetrics
from .cluster_discovery import ClusterDiscovery
from .cluster_sync import ClusterSync


class ClusterManager:
    def __init__(self):
        self.registry = ClusterRegistry()
        self.health_monitor = HealthMonitor(self.registry)
        self.leader_election = LeaderElection(self.registry)
        self.failover_manager = FailoverManager(self.registry)

        self.state = ClusterState()

        self.metrics = ClusterMetrics(
            self.registry,
            self.state,
        )

        self.discovery = ClusterDiscovery(
            self.registry,
        )

        self.sync = ClusterSync(
            self.registry,
            self.state,
        )

    def add_node(
        self,
        node_id: str,
        host: str,
        port: int,
        role: str = "worker",
    ) -> ClusterNode:
        node = self.discovery.register_node(
            node_id=node_id,
            host=host,
            port=port,
            role=role,
        )

        self.state.update_status("active")

        return node

    def remove_node(self, node_id: str) -> None:
        self.registry.unregister(node_id)

    def heartbeat(self, node_id: str) -> bool:
        node = self.registry.get(node_id)

        if node is None:
            return False

        node.heartbeat()
        return True

    def check_health(self) -> None:
        self.health_monitor.check()

    def elect_leader(self):
        self.check_health()

        leader = self.leader_election.elect()

        if leader:
            self.state.set_leader(leader.node_id)

        return leader

    def recover_cluster(self):
        self.check_health()

        leader = self.failover_manager.recover()

        if leader:
            self.state.set_leader(leader.node_id)

        return leader

    def get_metrics(self):
        self.check_health()
        return self.metrics.summary()

    def get_cluster_snapshot(self):
        return self.discovery.snapshot()

    def export_cluster_state(self):
        return self.sync.export_state()

    def import_cluster_state(self, data):
        self.sync.import_state(data)

    def online_nodes(self):
        self.check_health()
        return self.registry.online_nodes()
