from db.database import get_db

async def get_books(keyword: str):
    db = await get_db()
    query = """
    SELECT id, title, author, category, price, stock
    FROM books
    WHERE title LIKE ? OR author LIKE ? OR category LIKE ?
    """
    cursor = await db.execute(
        query,
        (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
    )
    rows = await cursor.fetchall()
    await db.close()
    return rows


async def add_to_cart(user_id, book_id, qty=1):
    db = await get_db()
    await db.execute(
        "INSERT INTO cart (user_id, book_id, quantity, status) VALUES (?, ?, ?, 'in_cart')",
        (user_id, book_id, qty)
    )
    await db.commit()
    await db.close()


async def get_cart(user_id):
    db = await get_db()
    cursor = await db.execute("""
        SELECT b.title, b.price, c.quantity
        FROM cart c
        JOIN books b ON c.book_id = b.id
        WHERE c.user_id = ? AND c.status='in_cart'
    """, (user_id,))
    rows = await cursor.fetchall()
    await db.close()
    return rows
