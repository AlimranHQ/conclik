import asyncio

from app.core.workforce_coordination.workforce_load_balancer import (
    WorkforceLoadBalancer,
)


async def run():
    balancer = WorkforceLoadBalancer()

    workers = [
        {"name": "worker_alpha", "load": 70},
        {"name": "worker_beta", "load": 35},
        {"name": "worker_gamma", "load": 55},
    ]

    result = await balancer.balance(workers)

    print(result)

    load_balance = result["load_balance"]

    assert result["status"] == "workforce_load_balanced"
    assert load_balance["selected_worker"] == "worker_beta"
    assert load_balance["worker_count"] == 3
    assert load_balance["selected_load"] == 35
    assert load_balance["mode"] == "balanced_workforce_execution"
    assert load_balance["recommendation"] == "assign_to_lowest_load_worker"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Load Balancer")
