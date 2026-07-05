import json

class GraphBuilder:
    def build_graph(self, nodes: list, edges: list) -> dict:
        return {"nodes": nodes, "edges": edges}

    def add_node(self, graph: dict, node: dict) -> dict:
        graph["nodes"].append(node)
        return graph

    def add_edge(self, graph: dict, from_id: str, to_id: str, label: str = None) -> dict:
        edge = {"from": from_id, "to": to_id}
        if label:
            edge["label"] = label
        graph["edges"].append(edge)
        return graph