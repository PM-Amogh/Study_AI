from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from services.llm.llm_interface import LLMInterface
from services.memory.conversation_manager import ConversationManager
from services.rag.retriever import Retriever

router = APIRouter()
llm = LLMInterface()
conv_manager = ConversationManager()
retriever = Retriever()

class ChatMessage(BaseModel):
    content: str
    session_id: Optional[str] = None
    use_rag: bool = True

class ChatResponse(BaseModel):
    response: str
    session_id: str
    sources: Optional[List[str]] = None

@router.post("/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    try:
        session_id = message.session_id or conv_manager.create_session()
        
        context = None
        sources = None
        
        if message.use_rag:
            try:
                sources = await retriever.get_relevant_docs(message.content)
                context = await retriever.get_context(message.content)
            except Exception as e:
                pass
        
        history = conv_manager.get_history(session_id)
        response = await llm.generate(message.content, context, history)
        
        conv_manager.add_message(session_id, "user", message.content)
        conv_manager.add_message(session_id, "assistant", response)
        
        return ChatResponse(response=response, session_id=session_id, sources=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/clear")
async def clear_session(session_id: str):
    conv_manager.clear_session(session_id)
    return {"message": "Session cleared"}