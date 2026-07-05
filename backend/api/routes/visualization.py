from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.visualization.mindmap_generator import MindMapGenerator
from services.visualization.flowchart_generator import FlowchartGenerator

router = APIRouter()
mindmap_gen = MindMapGenerator()
flowchart_gen = FlowchartGenerator()

class VisualizationRequest(BaseModel):
    topic: str
    max_nodes: int = 20
    layout: str = "force_directed"

@router.post("/mindmap")
async def generate_mindmap(request: VisualizationRequest):
    try:
        mindmap = await mindmap_gen.generate(request.topic, request.max_nodes, request.layout)
        return {"mindmap": mindmap}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/flowchart")
async def generate_flowchart(request: VisualizationRequest):
    try:
        flowchart = await flowchart_gen.generate(request.topic, request.max_nodes, request.layout)
        return {"flowchart": flowchart}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))