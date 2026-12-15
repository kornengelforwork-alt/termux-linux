import json
import os
import sys

FILE_VAULT = "kornengel_vault.json"

os.system("clear")
lang = input("1. ภาษาไทย / 2. English: ")
is_th = (lang == "1")
def t(th, en): return th if is_th else en

def load_vault():
    if os.path.exists(FILE_VAULT):
        try:
            with open(FILE_VAULT, "r", encoding="utf-8") as f:
                return json.load(f)
        except: return {}
    return {}

def save_vault(data):
    with open(FILE_VAULT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

vault = load_vault()

if not vault:
    print(t("=== สร้างตู้เซฟใหม่ ===", "=== Create Vault ==="))
    pw = input(t("ตั้งรหัสผ่านหลัก: ", "Set Password: "))
    hint = input(t("ตั้งคำใบ้: ", "Set Hint: "))
    vault = {"password": pw, "hint": hint, "data": {}}
    save_vault(vault)
    print(t("✅ สร้างสำเร็จ!", "✅ Created!"))
    input(t("(กด Enter...)", "(Press Enter...)"))

os.system("clear")
while True:
    pw_input = input(t("🔐 ใส่รหัสผ่านหลัก: ", "🔐 Enter Password: "))
    if pw_input == vault.get("password"):
        break
    print(t("❌ รหัสผิด!", "❌ Wrong password!"))
    print(t(f"💡 คำใบ้: {vault.get('hint', 'ไม่มี')}", f"💡 Hint: {vault.get('hint', 'None')}"))
    input(t("(กด Enter เพื่อลองใหม่...)", "(Press Enter to retry...)"))

while True:
    os.system("clear")
    print(t("=== 🗄️ ตู้เซฟ ===", "=== 🗄️ Vault ==="))
    print(t("1. เพิ่มข้อมูล", "1. Add Data"))
    print(t("2. ดูข้อมูล", "2. View Data"))
    print(t("3. ลบข้อมูล", "3. Delete Data"))
    print(t("4. ออกจากโปรแกรม", "4. Exit"))
    print(t("5. เปลี่ยนรหัสผ่านและคำใบ้", "5. Change Password & Hint"))
    
    choice = input(t("เลือกเมนู: ", "Choose: "))

    if choice == "1":
        name = input(t("ชื่อแอป/เว็บ: ", "App/Web: "))
        pwd = input(t("รหัสผ่าน: ", "Password: "))
        vault.setdefault("data", {})[name] = pwd
        save_vault(vault)
        print(t("✅ บันทึกแล้ว!", "✅ Saved!"))
        input(t("(กด Enter...)", "(Press Enter...)"))
        
    elif choice == "2":
        print(t("\n--- ข้อมูล ---", "\n--- Data ---"))
        if not vault.get("data"):
            print(t("(ว่างเปล่า)", "(Empty)"))
        else:
            for k, v in vault["data"].items(): print(f"🔑 {k} : {v}")
        input(t("\n(กด Enter...)", "\n(Press Enter...)"))
        
    elif choice == "3":
        name = input(t("ชื่อที่ต้องการลบ: ", "Name to delete: "))
        if name in vault.get("data", {}):
            del vault["data"][name]
            save_vault(vault)
            print(t("✅ ลบแล้ว!", "✅ Deleted!"))
        else: print(t("❌ ไม่พบชื่อนี้", "❌ Not found"))
        input(t("(กด Enter...)", "(Press Enter...)"))
        
    elif choice == "4":
        break
        
    elif choice == "5":
        new_pw = input(t("ตั้งรหัสผ่านใหม่: ", "New password: "))
        new_hint = input(t("ตั้งคำใบ้ใหม่: ", "New hint: "))
        vault["password"] = new_pw
        vault["hint"] = new_hint
        save_vault(vault)
        print(t("✅ เปลี่ยนรหัสและคำใบ้สำเร็จ!", "✅ Updated!"))
        input(t("(กด Enter...)", "(Press Enter...)"))
