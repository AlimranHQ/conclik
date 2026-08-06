class KnowledgeGraphManager:

    def __init__(self):
        self.nodes = []

    def add_node(self, node):

        self.nodes.append(node)

        return {
            "status": "node_added",
            "node": node
        }

    def graph(self):

        return {
            "status": "knowledge_graph_ready",
            "nodes": self.nodes,
            "count": len(self.nodes)
        }
