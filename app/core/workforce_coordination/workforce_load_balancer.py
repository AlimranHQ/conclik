class WorkforceLoadBalancer:

    async def balance(self, workers):
        if not workers:
            return {
                "status": "workforce_load_balanced",
                "load_balance": {
                    "selected_worker": None,
                    "worker_count": 0,
                    "mode": "no_workers",
                    "recommendation": "initialize_workforce"
                }
            }

        selected_worker = min(
            workers,
            key=lambda worker: worker.get("load", 0)
        )

        return {
            "status": "workforce_load_balanced",
            "load_balance": {
                "selected_worker": selected_worker["name"],
                "worker_count": len(workers),
                "selected_load": selected_worker.get("load", 0),
                "mode": "balanced_workforce_execution",
                "recommendation": "assign_to_lowest_load_worker"
            }
        }
