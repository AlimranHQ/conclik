class SearchIndexLoader:

    def __init__(self):
        self.index = []

    def add(self, item):

        self.index.append(item)

        return {
            "status": "search_index_added",
            "item": item
        }

    def load(self):

        return {
            "status": "search_index_ready",
            "items": self.index,
            "count": len(self.index)
        }
