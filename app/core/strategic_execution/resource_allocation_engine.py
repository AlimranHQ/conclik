class ResourceAllocationEngine:

    async def allocate(
        self,
        execution,
        resources,
    ):
        readiness_score = execution.get(
            "readiness_score",
            0,
        )

        total_resources = resources.get(
            "total",
            0,
        )

        if readiness_score >= 90:
            allocation_mode = "priority_allocation"
            allocation_ratio = 0.90
        elif readiness_score >= 75:
            allocation_mode = "balanced_allocation"
            allocation_ratio = 0.75
        else:
            allocation_mode = "conservative_allocation"
            allocation_ratio = 0.50

        allocated_resources = round(
            total_resources * allocation_ratio,
            2,
        )

        return {
            "status": "resource_allocation_completed",
            "allocation": {
                "mode": allocation_mode,
                "allocation_ratio": allocation_ratio,
                "allocated_resources": allocated_resources,
                "readiness_score": readiness_score,
                "resource_utilization": round(
                    allocation_ratio * 100,
                    2,
                ),
            },
        }
