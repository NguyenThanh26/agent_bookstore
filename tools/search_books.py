import sqlite3

DB_PATH = "bookstore.db"

async def search_books_tool(keyword: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    SELECT id, title, author, price, stock
    FROM books
    WHERE title LIKE ? OR author LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))
    rows = c.fetchall()
    conn.close()
    return rows
