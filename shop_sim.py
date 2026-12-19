import os
import json
from datetime import datetime

HISTORY_FILE = "sales_history.json"

def clear():
    os.system("clear")

def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def save_history(data):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def main():
    clear()
    print("=====================================")
    print("  Select Language / เลือกภาษา")
    print("=====================================")
    print("1. ภาษาไทย")
    print("2. English")
    lang = ""
    while lang not in ["1", "2"]:
        lang = input("Choose / เลือก: ").strip()
    is_th = (lang == "1")

    def t(th, en):
        return th if is_th else en

    products = {
        1: {"name": t("น้ำดื่ม", "Water"), "price": 10},
        2: {"name": t("ขนมปัง", "Bread"), "price": 25},
        3: {"name": t("ปากกา", "Pen"), "price": 15},
        4: {"name": t("สมุด", "Notebook"), "price": 35},
        5: {"name": t("ชาเขียว", "Green Tea"), "price": 20},
    }

    cart = {}
    history = load_history()

    while True:
        clear()
        print("=====================================")
        print(t("=== ระบบร้านค้าจำลอง (Kornengel Shop) ===", "=== Kornengel Shop Simulator ==="))
        print("=====================================")
        print(t("1. ดูรายการสินค้า", "1. View Products"))
        print(t("2. เพิ่มสินค้าลงตะกร้า", "2. Add to Cart"))
        print(t("3. ดูตะกร้าและยอดรวม", "3. View Cart & Total"))
        print(t("4. ชำระเงิน (Checkout)", "4. Checkout"))
        print(t("5. ประวัติการขาย", "5. Sales History"))
        print(t("6. ออกจากโปรแกรม", "6. Exit"))
        choice = input(t("เลือกเมนู: ", "Choose menu: ")).strip()

        if choice == "1":
            clear()
            print(t("--- รายการสินค้า ---", "--- Product List ---"))
            for pid, info in products.items():
                print(f"  {pid}. {info['name']} - {info['price']} {t('บาท','THB')}")
            input(t("\n(กด Enter เพื่อกลับ...)", "\n(Press Enter...)"))

        elif choice == "2":
            clear()
            print(t("--- เพิ่มสินค้าลงตะกร้า ---", "--- Add to Cart ---"))
            try:
                pid = int(input(t("ระบุรหัสสินค้า (1-5): ", "Enter product ID (1-5): ")))
                if pid not in products:
                    print(t("❌ ไม่พบสินค้ารหัสนี้", "❌ Product not found"))
                    input(t("(กด Enter...)", "(Press Enter...)"))
                    continue
                qty = int(input(t("ระบุจำนวน: ", "Enter quantity: ")))
                if qty <= 0:
                    print(t("❌ จำนวนต้องมากกว่า 0", "❌ Quantity must be > 0"))
                    input(t("(กด Enter...)", "(Press Enter...)"))
                    continue
                cart[pid] = cart.get(pid, 0) + qty
                print(t(f"✅ เพิ่ม {products[pid]['name']} x{qty} ลงตะกร้าแล้ว", f"✅ Added {products[pid]['name']} x{qty}"))
            except ValueError:
                print(t("❌ กรุณาใส่ตัวเลขเท่านั้น", "❌ Please enter numbers only"))
            input(t("(กด Enter...)", "(Press Enter...)"))

        elif choice == "3":
            clear()
            print(t("--- ตะกร้าสินค้า ---", "--- Your Cart ---"))
            if not cart:
                print(t("(ตะกร้าว่าง)", "(Cart is empty)"))
            else:
                total = 0
                for pid, qty in cart.items():
                    sub = products[pid]["price"] * qty
                    total += sub
                    print(f"  {products[pid]['name']} x{qty} = {sub} {t('บาท','THB')}")
                print("-------------------------------------")
                print(t(f"รวมทั้งหมด: {total} บาท", f"Total: {total} THB"))
            input(t("\n(กด Enter...)", "\n(Press Enter...)"))

        elif choice == "4":
            clear()
            if not cart:
                print(t("❌ ตะกร้าว่าง ไม่สามารถชำระเงินได้", "❌ Cart is empty"))
                input(t("(กด Enter...)", "(Press Enter...)"))
                continue
            total = sum(products[pid]["price"] * qty for pid, qty in cart.items())
            print(t(f"ยอดที่ต้องชำระ: {total} บาท", f"Total to pay: {total} THB"))
            try:
                cash = int(input(t("รับเงินมา: ", "Cash received: ")))
                if cash < total:
                    print(t("❌ เงินไม่พอ", "❌ Not enough money"))
                else:
                    change = cash - total
                    print(t(f"✅ ทอนเงิน: {change} บาท", f"✅ Change: {change} THB"))
                    record = {
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "items": {products[pid]["name"]: qty for pid, qty in cart.items()},
                        "total": total,
                        "cash": cash,
                        "change": change
                    }
                    history.append(record)
                    save_history(history)
                    cart.clear()
                    print(t("🧾 บันทึกการขายเรียบร้อย!", "🧾 Sale recorded!"))
            except ValueError:
                print(t("❌ กรุณาใส่ตัวเลขเท่านั้น", "❌ Please enter numbers only"))
            input(t("(กด Enter...)", "(Press Enter...)"))

        elif choice == "5":
            clear()
            print(t("--- ประวัติการขาย ---", "--- Sales History ---"))
            if not history:
                print(t("(ยังไม่มีประวัติ)", "(No history yet)"))
            else:
                for idx, rec in enumerate(history, 1):
                    print(f"\n[{idx}] {rec['time']}")
                    for name, qty in rec["items"].items():
                        print(f"   - {name} x{qty}")
                    print(t(f"   รวม: {rec['total']} | รับ: {rec['cash']} | ทอน: {rec['change']}", f"   Total: {rec['total']} | Cash: {rec['cash']} | Change: {rec['change']}"))
            input(t("\n(กด Enter...)", "\n(Press Enter...)"))

        elif choice == "6":
            print(t("ขอบคุณที่ใช้บริการ! บายบาย 👋", "Thank you! Goodbye 👋"))
            break

        else:
            print(t("❌ เลือกเมนูไม่ถูกต้อง", "❌ Invalid menu"))
            input(t("(กด Enter...)", "(Press Enter...)"))

if __name__ == "__main__":
    main()
