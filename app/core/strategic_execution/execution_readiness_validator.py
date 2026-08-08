class ExecutionReadinessValidator:

    async def validate(
        self,
        execution,
        allocation,
    ):
        readiness_score = execution.get(
            "readiness_score",
            0,
        )

        utilization = allocation.get(
            "resource_utilization",
            0,
        )

        if (
            readiness_score >= 90
            and utilization >= 90
        ):
            validation_score = round(
                readiness_score * 0.60
                + utilization * 0.40,
                2,
            )

            status = "execution_ready"
            recommendation = (
                "authorize_strategic_execution"
            )

        elif (
            readiness_score >= 75
            and utilization >= 75
        ):
            validation_score = round(
                readiness_score * 0.60
                + utilization * 0.40,
                2,
            )

            status = "conditionally_ready"
            recommendation = (
                "prepare_before_authorization"
            )

        else:
            validation_score = round(
                readiness_score * 0.60
                + utilization * 0.40,
                2,
            )

            status = "not_ready"
            recommendation = (
                "reassess_execution_requirements"
            )

        return {
            "status": "execution_readiness_validated",
            "validation": {
                "score": validation_score,
                "status": status,
                "recommendation": recommendation,
                "readiness_score": readiness_score,
                "resource_utilization": utilization,
            },
        }
