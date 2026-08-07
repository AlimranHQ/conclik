class OptimizationRegistry:

    def __init__(self):
        self.optimizations = {}


    def register(self, name, optimization_type):

        self.optimizations[name] = {
            "type": optimization_type,
            "active": True
        }

        return {
            "status": "optimization_registered",
            "optimization": name,
            "type": optimization_type,
            "count": len(self.optimizations)
        }


    def list_optimizations(self):

        return {
            "status": "optimizations_available",
            "optimizations": self.optimizations,
            "count": len(self.optimizations)
        }
