import json
import time

FILE = "logs/pending_payments.json"

print("=== OWNER PAYMENT TERMINAL ===")

while True:
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()

        if not lines:
            time.sleep(3)
            continue

        print("\nCác giao dịch chờ xác nhận:")
        for i, line in enumerate(lines):
            print(f"{i}: {line.strip()}")

        idx = int(input("Chọn index để xác nhận: "))
        decision = input("Đã nhận tiền? (yes/no): ")

        if decision.lower() == "yes":
            print(" Xác nhận thanh toán thành công cho user.")
        else:
            print(" Thanh toán chưa thành công.")

        lines.pop(idx)
        with open(FILE, "w", encoding="utf-8") as f:
            f.writelines(lines)

    except Exception as e:
        time.sleep(3)
