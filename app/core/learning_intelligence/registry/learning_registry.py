class LearningRegistry:

    def __init__(self):
        self.learning_items = {}


    def register(self, name, learning_type):

        self.learning_items[name] = {
            "type": learning_type,
            "active": True
        }

        return {
            "status": "learning_registered",
            "learning": name,
            "type": learning_type,
            "count": len(self.learning_items)
        }


    def list_learning(self):

        return {
            "status": "learning_items_available",
            "learning": self.learning_items,
            "count": len(self.learning_items)
        }
