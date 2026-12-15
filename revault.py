import json
import os
import sys

FILE_VAULT = "kornengel_vault.json"

os.system("clear")
lang = input("1. ภาษาไทย / 2. English: ")
is_th = (lang == "1")
def t(th, en): return th if is_th else en

if not os.path.exists(FILE_VAULT):
    print(t("❌ ไม่พบไฟล์ตู้เซฟ!", "❌ Vault file not found!"))
    sys.exit()

try:
    with open(FILE_VAULT, "r", encoding="utf-8") as f:
        vault = json.load(f)
except:
    print(t("❌ ไฟล์เสียหาย!", "❌ Corrupted file!"))
    sys.exit()

os.system("clear")
print(t("=== 🚑 โปรแกรมกู้คืนตู้เซฟ ===", "=== 🚑 Vault Recovery ==="))
print("----------------------------------")

# 1. ให้ใส่คำใบ้ (เพื่อยืนยันตัวตน) - ไม่โชว์คำใบ้แล้ว
hint_input = input(t("กรุณาพิมพ์คำใบ้เพื่อยืนยัน: ", "Enter hint to verify: "))

if hint_input == vault.get("hint"):
    print(t("\n✅ คำใบ้ถูกต้อง!", "\n✅ Hint correct!"))
    
    # 2. ถามเปลี่ยนรหัสผ่าน
    ans = input(t("ต้องการเปลี่ยนรหัสผ่านหรือไม่? (y/n): ", "Change password? (y/n): ")).strip().lower()
    
    if ans == 'y':
        new_pw = input(t("ตั้งรหัสผ่านใหม่: ", "New password: "))
        new_hint = input(t("ตั้งคำใบ้ใหม่: ", "New hint: "))
        
        # 3. แก้ไขไฟล์ JSON ทันที
        vault["password"] = new_pw
        vault["hint"] = new_hint
        
        with open(FILE_VAULT, "w", encoding="utf-8") as f:
            json.dump(vault, f, ensure_ascii=False, indent=4)
            
        print(t("\n🎉 เปลี่ยนรหัสผ่านและอัปเดตไฟล์สำเร็จ!", "\n🎉 Password changed and file updated!"))
    else:
        print(t("ยกเลิกการเปลี่ยนรหัส", "Cancelled."))
else:
    print(t("\n❌ คำใบ้ผิด! ไม่สามารถเข้าถึงได้", "\n❌ Wrong hint! Access denied."))
