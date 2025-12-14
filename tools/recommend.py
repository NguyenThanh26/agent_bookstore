import sqlite3

DB_PATH = "bookstore.db"

async def recommend_books(book_id: int):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT category, price FROM books WHERE id=?", (book_id,))
    cat, price = c.fetchone()

    c.execute("""
    SELECT title, price
    FROM books
    WHERE category=? AND stock>0 AND price BETWEEN ? AND ?
    LIMIT 3
    """, (cat, price*0.8, price*1.2))

    rows = c.fetchall()
    conn.close()

    return [{"title": r[0], "price": r[1]} for r in rows]
