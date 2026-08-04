"""
Conclik Autonomous Decision Rules Engine V1
"""


class RuleEngine:

    async def evaluate(self, context):

        rules = []

        decision = "continue"

        if isinstance(context, dict):

            status = context.get(
                "status",
                "unknown"
            )

            score = context.get(
                "score",
                100
            )

            if status in (
                "failed",
                "error",
            ):
                rules.append(
                    "failure_detected"
                )
                decision = "recover"

            elif score < 90:
                rules.append(
                    "optimization_required"
                )
                decision = "optimize"

            else:
                rules.append(
                    "execution_healthy"
                )

        return {
            "status": "rules_evaluated",
            "rules": rules,
            "decision": decision,
        }


    async def run(self, context):

        return await self.evaluate(
            context
        )


rule_engine = RuleEngine()
