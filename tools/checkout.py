from db.crud import get_cart

BANK_INFO = {
    "bank": "Vietcombank",
    "account": "123456789",
    "name": "NGUYEN VAN A"
}

async def checkout_tool(user_id):
    cart = await get_cart(user_id)
    if not cart:
        return " Giỏ hàng trống, không thể thanh toán."

    total = sum(item[1]*item[2] for item in cart)

    msg = " Đơn hàng của bạn:\n"
    for item in cart:
        msg += f"- {item[0]} x{item[2]}\n"

    msg += f"""
    Tổng tiền: {total}đ
    Ngân hàng: {BANK_INFO['bank']}
    Tên TK: {BANK_INFO['name']}
    STK: {BANK_INFO['account']}

    Vui lòng quét QR và xác nhận sau khi thanh toán.
"""
    return msg
