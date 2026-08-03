from .cluster_manager import ClusterManager


class ClusterOrchestrator:
    def __init__(self):
        self.cluster_manager = ClusterManager()

    def start_cluster(self):
        self.cluster_manager.state.update_status("running")
        return {
            "status": "cluster_started"
        }

    def stop_cluster(self):
        self.cluster_manager.state.update_status("stopped")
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

    def snapshot(self):
        return self.cluster_manager.get_cluster_snapshot()
