class WorkforceTaskRouter:

    async def route(self, task, workers):
        if not workers:
            return {
                "status": "workforce_task_routing_completed",
                "routing": {
                    "task": task,
                    "selected_worker": None,
                    "worker_count": 0,
                    "recommendation": "initialize_workforce"
                }
            }

        selected_worker = max(
            workers,
            key=lambda worker: worker.get("score", 0)
        )

        return {
            "status": "workforce_task_routing_completed",
            "routing": {
                "task": task,
                "selected_worker": selected_worker["name"],
                "worker_count": len(workers),
                "recommendation": "assign_task_to_selected_worker"
            }
        }
