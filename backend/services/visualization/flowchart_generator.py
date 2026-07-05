import json
import re
from services.llm.llm_interface import LLMInterface

class FlowchartGenerator:
    def __init__(self):
        self.llm = LLMInterface()

    async def generate(self, topic: str, max_nodes: int = 20, layout: str = "hierarchical") -> dict:
        result = await self.llm.generate_teaching(topic, "flowchart")
        
        try:
            json_match = re.search(r'\{[\s\S]*\}', result)
            if json_match:
                data = json.loads(json_match.group())
                nodes = data.get("nodes", [])
                edges = data.get("edges", [])
                
                if nodes and edges:
                    return {
                        "topic": topic,
                        "layout": layout,
                        "nodes": nodes[:max_nodes],
                        "edges": edges
                    }
        except (json.JSONDecodeError, Exception):
            pass
        
        parsed = self._parse_text_flowchart(result, topic)
        if parsed["nodes"]:
            return {
                "topic": topic,
                "layout": layout,
                "nodes": parsed["nodes"][:max_nodes],
                "edges": parsed["edges"]
            }
        
        return self._create_fallback_flowchart(topic, layout, max_nodes)
    
    def _parse_text_flowchart(self, text: str, topic: str) -> dict:
        nodes = []
        edges = []
        lines = text.strip().split('\n')
        
        node_counter = 0
        prev_node = None
        
        start_node = {"id": "1", "label": f"Start: {topic}", "type": "start"}
        nodes.append(start_node)
        node_counter = 1
        prev_node = "1"
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('```') or line.startswith('Hotspot') or line.startswith('Effects') or line.startswith('Bloom'):
                continue
            
            line = re.sub(r'^[|\-–—\\]+', '', line).strip()
            if not line or len(line) < 2:
                continue
            
            if '?' in line:
                node_type = "decision"
            else:
                node_type = "process"
            
            label = line[:50]
            node_counter += 1
            node_id = str(node_counter)
            nodes.append({"id": node_id, "label": label, "type": node_type})
            edges.append({"from": prev_node, "to": node_id, "label": ""})
            prev_node = node_id
        
        if nodes:
            node_counter += 1
            end_node = {"id": str(node_counter), "label": f"End: {topic}", "type": "end"}
            nodes.append(end_node)
            edges.append({"from": prev_node, "to": str(node_counter), "label": ""})
        
        return {"nodes": nodes, "edges": edges}
    
    def _create_fallback_flowchart(self, topic: str, layout: str, max_nodes: int) -> dict:
        nodes = [
            {"id": "1", "label": f"Start: {topic}", "type": "start"},
            {"id": "2", "label": "Understand Basics", "type": "process"},
            {"id": "3", "label": "Key Concepts?", "type": "decision"},
            {"id": "4", "label": "Learn Implementation", "type": "process"},
            {"id": "5", "label": "Practice & Build", "type": "process"},
            {"id": "6", "label": f"Complete: {topic}", "type": "end"}
        ]
        
        edges = [
            {"from": "1", "to": "2", "label": ""},
            {"from": "2", "to": "3", "label": ""},
            {"from": "3", "to": "4", "label": "Yes"},
            {"from": "3", "to": "5", "label": "No"},
            {"from": "4", "to": "5", "label": ""},
            {"from": "5", "to": "6", "label": ""}
        ]
        
        return {"topic": topic, "layout": layout, "nodes": nodes, "edges": edges}