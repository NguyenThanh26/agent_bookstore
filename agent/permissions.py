from db.database import get_db

async def get_role(user_id: str):
    db = await get_db()
    cursor = await db.execute(
        "SELECT role FROM users WHERE user_id=?", (user_id,)
    )
    row = await cursor.fetchone()
    await db.close()
    return row[0] if row else "user"


async def is_owner(user_id: str) -> bool:
    return await get_role(user_id) == "owner"
