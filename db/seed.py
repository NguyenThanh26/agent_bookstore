import asyncio
import aiosqlite
import os

DB_PATH = "bookstore.db"
SCHEMA_PATH = os.path.join("db", "schema.sql")


async def seed():
    async with aiosqlite.connect(DB_PATH) as db:
        # 1. Load schema
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            schema_sql = f.read()

        await db.executescript(schema_sql)

        # 2. Seed users
        await db.execute(
            "INSERT OR IGNORE INTO users (id) VALUES (?)",
            ("user_demo",)
        )

        # 3. Seed books
        books = [
            ("The Hobbit", "Tolkien", "Fantasy", 120000, 5),
            ("Lord of the Rings", "Tolkien", "Fantasy", 250000, 0),
            ("Harry Potter", "J.K Rowling", "Fantasy", 150000, 10),
            ("Clean Code", "Robert C. Martin", "Programming", 180000, 3),
        ]

        await db.executemany(
            """
            INSERT INTO books (title, author, category, price, stock)
            VALUES (?, ?, ?, ?, ?)
            """,
            books
        )

        await db.commit()

    print("✅ Database initialized & seeded successfully")


if __name__ == "__main__":
    asyncio.run(seed())
