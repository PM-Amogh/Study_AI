import aiosqlite
from pathlib import Path
from config.settings import settings

class SQLiteManager:
    def __init__(self):
        self.db_path = settings.DATABASE_PATH

    async def init_db(self):
        async with aiosqlite.connect(self.db_path) as db:
            with open(Path(__file__).parent / "schema.sql", "r") as f:
                await db.executescript(f.read())

    async def execute(self, query: str, params: tuple = None):
        async with aiosqlite.connect(self.db_path) as db:
            if params:
                await db.execute(query, params)
            else:
                await db.execute(query)
            await db.commit()

    async def fetch_all(self, query: str, params: tuple = None) -> list:
        async with aiosqlite.connect(self.db_path) as db:
            if params:
                cursor = await db.execute(query, params)
            else:
                cursor = await db.execute(query)
            return await cursor.fetchall()

    async def fetch_one(self, query: str, params: tuple = None) -> dict:
        async with aiosqlite.connect(self.db_path) as db:
            if params:
                cursor = await db.execute(query, params)
            else:
                cursor = await db.execute(query)
            return await cursor.fetchone()