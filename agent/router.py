def detect_intent(text: str) -> str:
    t = text.lower()
    
    search_keywords = [
        "tìm", "xem", "mua",
        "sách", "gợi ý",
        "lấy"
    ]


    if any(k in t for k in search_keywords):
        return "search"

    # ======================
    # CART
    # ======================
    if "thêm" in t and "giỏ" in t:
        return "add_to_cart"

    if "xem giỏ" in t or ("giỏ" in t and "xem" in t):
        return "view_cart"

    # ======================
    # PAYMENT
    # ======================
    if "thanh toán" in t:
        return "checkout"

    if "xác nhận" in t:
        return "confirm_payment"

    if "huỷ" in t or "hủy" in t:
        return "cancel"

    # ======================
    # RECOMMEND
    # ======================
    if "gợi ý" in t:
        return "recommend"

    return "out_of_scope"
