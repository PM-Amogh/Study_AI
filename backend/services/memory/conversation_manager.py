import uuid
from typing import Dict, List
from database.sqlite_manager import SQLiteManager

class ConversationManager:
    def __init__(self):
        self.db = SQLiteManager()
        self.sessions: Dict[str, List[dict]] = {}

    def create_session(self) -> str:
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = []
        return session_id

    def add_message(self, session_id: str, role: str, content: str):
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        self.sessions[session_id].append({"role": role, "content": content})

    def get_history(self, session_id: str) -> List[dict]:
        return self.sessions.get(session_id, [])

    def clear_session(self, session_id: str):
        if session_id in self.sessions:
            self.sessions[session_id] = []