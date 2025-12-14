import aiosqlite

DB_PATH = "bookstore.db"

async def get_db():
    return await aiosqlite.connect(DB_PATH)
