CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    category TEXT,
    price INTEGER,
    stock INTEGER
);

CREATE TABLE IF NOT EXISTS cart (
    user_id TEXT,
    book_id INTEGER,
    quantity INTEGER
);

CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    total INTEGER,
    status TEXT
);
