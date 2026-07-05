import json
from pathlib import Path

class SessionStore:
    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.sessions_file = data_dir / "sessions.json"

    def save_session(self, session_id: str, data: dict):
        sessions = self.load_all()
        sessions[session_id] = data
        self.sessions_file.write_text(json.dumps(sessions))

    def load_session(self, session_id: str) -> dict:
        sessions = self.load_all()
        return sessions.get(session_id, {})

    def load_all(self) -> dict:
        if self.sessions_file.exists():
            return json.loads(self.sessions_file.read_text())
        return {}

    def delete_session(self, session_id: str):
        sessions = self.load_all()
        if session_id in sessions:
            del sessions[session_id]
            self.sessions_file.write_text(json.dumps(sessions))