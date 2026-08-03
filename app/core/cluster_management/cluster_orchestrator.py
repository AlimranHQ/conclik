from .cluster_manager import ClusterManager
from .distributed_coordinator import DistributedCoordinator


class ClusterOrchestrator:
    def __init__(self):
        self.cluster_manager = ClusterManager()
        self.coordinator = DistributedCoordinator(
            self.cluster_manager
        )

    def start_cluster(self):
        self.cluster_manager.state.update_status(
            "running"
        )

        return {
            "status": "cluster_started"
        }

    def stop_cluster(self):
        self.cluster_manager.state.update_status(
            "stopped"
        )

        return {
            "status": "cluster_stopped"
        }

    def health_check(self):
        self.cluster_manager.check_health()

        return self.cluster_manager.get_metrics()

    def elect_leader(self):
        leader = self.cluster_manager.elect_leader()

        if leader:
            return {
                "leader": leader.node_id
            }

        return {
            "leader": None
        }

    def coordinate(
        self,
        command: str,
        payload: dict,
    ):
        return self.coordinator.coordinate(
            command,
            payload,
        )

    def broadcast(
        self,
        event: str,
        payload: dict,
    ):
        return self.coordinator.broadcast(
            event,
            payload,
        )

    def snapshot(self):
        return self.cluster_manager.get_cluster_snapshot()
