class ResourceAllocationEngine:

    def __init__(self):
        self.allocations = []


    def allocate(self, resource, owner):

        allocation = {
            "resource": resource,
            "owner": owner,
            "allocated": True
        }

        self.allocations.append(allocation)

        return {
            "status": "resource_allocated",
            "allocation": allocation,
            "count": len(self.allocations)
        }


    def list_allocations(self):

        return {
            "status": "allocations_available",
            "allocations": self.allocations,
            "count": len(self.allocations)
        }
