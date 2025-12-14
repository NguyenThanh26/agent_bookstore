from db.database import get_db

async def add_book(title, author, category, price, stock):
    db = await get_db()
    await db.execute(
        "INSERT INTO books (title, author, category, price, stock) VALUES (?, ?, ?, ?, ?)",
        (title, author, category, price, stock)
    )
    await db.commit()
    await db.close()
    return "✅ Đã thêm sách mới."


async def delete_book(book_id: int):
    db = await get_db()
    await db.execute("DELETE FROM books WHERE id=?", (book_id,))
    await db.commit()
    await db.close()
    return "🗑️ Đã xoá sách."
