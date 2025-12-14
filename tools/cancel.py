from db.database import get_db

async def cancel_cart(user_id):
    db = await get_db()
    await db.execute(
        "UPDATE cart SET status='cancelled' WHERE user_id=? AND status='in_cart'",
        (user_id,)
    )
    await db.commit()
    await db.close()
    return " Đã huỷ toàn bộ giỏ hàng."
