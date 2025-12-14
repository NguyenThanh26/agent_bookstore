from agent.parser import parse_add_to_cart
from agent.memory import set_pending, get_pending, clear_pending
from tools.search_books import search_books_tool
from tools.recommend import recommend_books
import sqlite3

DB_PATH = "bookstore.db"

async def add_cart_item(user_id, book_id, qty):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    INSERT INTO cart(user_id, book_id, quantity)
    VALUES (?, ?, ?)
    """, (user_id, book_id, qty))
    conn.commit()
    conn.close()

def handle_add_to_cart(user_id: str, text: str) -> str:
    pending = get_pending(user_id)

    # =====================
    # 1️⃣ ĐANG CHỜ PHẢN HỒI
    # =====================
    if pending:
        if pending["awaiting"] == "quantity":
            qty = int(text)
            add_cart_item(user_id, pending["book_id"], qty)
            clear_pending(user_id)
            return f"✅ Đã thêm {qty} cuốn vào giỏ hàng."

        if pending["awaiting"] == "book_choice":
            idx = int(text) - 1
            book = pending["books"][idx]
            set_pending(user_id, {
                "awaiting": "quantity",
                "book_id": book["id"]
            })
            return f"📦 Bạn muốn mua bao nhiêu cuốn **{book['title']}**?"

    # =====================
    # 2️⃣ PARSE ENTITY MỚI
    # =====================
    entity = parse_add_to_cart(text)
    books = search_books_tool(entity.book_name)

    if not books:
        return "❌ Không tìm thấy sách phù hợp."

    # =====================
    # 3️⃣ NHIỀU SÁCH → CHỌN
    # =====================
    if len(books) > 1:
        book_list = [{"id": b[0], "title": b[1], "stock": b[4]} for b in books]
        set_pending(user_id, {
            "awaiting": "book_choice",
            "books": book_list
        })

        msg = "📚 Mình tìm thấy:\n"
        for i, b in enumerate(book_list):
            msg += f"{i+1}. {b['title']}\n"
        msg += "👉 Bạn chọn số mấy?"
        return msg

    book = books[0]

    # =====================
    # 4️⃣ HẾT HÀNG
    # =====================
    if book[4] == 0:
        recs = recommend_books(book[0])
        msg = "❌ Sách hiện đang hết hàng.\n"
        msg += "📚 Gợi ý cho bạn:\n"
        for r in recs:
            msg += f"- {r['title']} ({r['price']}đ)\n"
        msg += "\n⏳ Bạn có thể quay lại mua sau 2 ngày."
        return msg

    # =====================
    # 5️⃣ THIẾU SỐ LƯỢNG
    # =====================
    if entity.quantity is None:
        set_pending(user_id, {
            "awaiting": "quantity",
            "book_id": book[0]
        })
        return f"📦 Bạn muốn mua bao nhiêu cuốn **{book[1]}**?"

    add_cart_item(user_id, book[0], entity.quantity)
    return f"✅ Đã thêm {entity.quantity} cuốn **{book[1]}** vào giỏ hàng."

def get_cart_items(user_id: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    SELECT b.title, b.price, c.quantity
    FROM cart c
    JOIN books b ON c.book_id = b.id
    WHERE c.user_id = ?
    """, (user_id,))
    rows = c.fetchall()
    conn.close()
    return rows

def view_cart_tool(user_id: str, text: str = "") -> str:
    items = get_cart_items(user_id)

    if not items:
        return "🛒 Giỏ hàng của bạn đang trống."

    msg = "🛒 **Giỏ hàng của bạn:**\n"
    total = 0

    for i, (title, price, qty) in enumerate(items, 1):
        subtotal = price * qty
        total += subtotal
        msg += f"{i}. {title} – {qty} x {price}đ = {subtotal}đ\n"

    msg += f"\n💰 **Tổng cộng:** {total}đ"
    msg += "\n👉 Bạn có thể thanh toán hoặc huỷ sản phẩm."

    return msg
