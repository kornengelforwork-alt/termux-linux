import os
import sys
import time

# --- ระบบจัดการภาษา (Language System) ---
lang = "th"

texts = {
    "th": {
        "choose_lang": "📁 KORNENGEL FILE EXPLORER\n\nเลือกภาษา / Select Language:\nพิมพ์ 't' สำหรับภาษาไทย\nพิมพ์ 'e' สำหรับ English\nเลือก: ",
        "invalid_lang": "❌ กรุณาพิมพ์ 't' หรือ 'e' เท่านั้น",
        "title": "==================================================",
        "app_name": "       📁 KORNENGEL FILE EXPLORER 📁       ",
        "current_path": " 📍 ตำแหน่งปัจจุบัน: {path}",
        "commands": " [0] ⬆️  ถอยกลับ (Go up)\n [mkdir <ชื่อ>] สร้างโฟลเดอร์\n [rm <เลข> <เลข>] ลบไฟล์ (คั่นด้วยช่องว่าง)\n [q] ออกจากโปรแกรม",
        "prompt": "\n เลือกหมายเลขเพื่อเข้าโฟลเดอร์ หรือพิมพ์คำสั่ง: ",
        "dir_item": " [{num:02d}] 📁 {name}/",
        "file_item": " [{num:02d}] 📄 {name} ({size} KB)",
        "empty": " (โฟลเดอร์ว่างเปล่า)",
        "not_found": "❌ ไม่พบหมายเลขนี้!",
        "created": "✅ สร้างโฟลเดอร์ '{name}' สำเร็จ!",
        "mkdir_fail": "❌ สร้างโฟลเดอร์ไม่ได้ (อาจมีชื่อนี้อยู่แล้ว หรือไม่มีสิทธิ์)",
        "deleted": "✅ ลบ '{name}' สำเร็จ!",
        "delete_fail": "❌ ลบไม่ได้ (อาจเป็นโฟลเดอร์ที่ไม่ว่าง หรือติดสิทธิ์ระบบ)",
        "confirm_del_multi": "⚠️ คุณแน่ใจหรือไม่ว่าจะลบรายการเหล่านี้?\n   {names}\n   (y/n): ",
        "cancelled": "❌ ยกเลิกการลบ",
        "invalid_cmd": "❌ ไม่รู้จักคำสั่งนี้",
        "press_enter": "\n(กด Enter เพื่อไปต่อ...)"
    },
    "en": {
        "choose_lang": "📁 KORNENGEL FILE EXPLORER\n\nSelect Language / เลือกภาษา:\nType 't' for Thai\nType 'e' for English\nChoose: ",
        "invalid_lang": "❌ Please type only 't' or 'e'",
        "title": "==================================================",
        "app_name": "       📁 KORNENGEL FILE EXPLORER 📁       ",
        "current_path": " 📍 Current Path: {path}",
        "commands": " [0] ⬆️  Go up\n [mkdir <name>] Create folder\n [rm <num> <num>] Delete files (space-separated)\n [q] Quit",
        "prompt": "\n Enter number to open folder, or type command: ",
        "dir_item": " [{num:02d}] 📁 {name}/",
        "file_item": " [{num:02d}] 📄 {name} ({size} KB)",
        "empty": " (Empty folder)",
        "not_found": "❌ Number not found!",
        "created": "✅ Folder '{name}' created!",
        "mkdir_fail": "❌ Cannot create folder (might exist or permission denied)",
        "deleted": "✅ Deleted '{name}' successfully!",
        "delete_fail": "❌ Cannot delete (might be non-empty or system restricted)",
        "confirm_del_multi": "⚠️ Are you sure you want to delete these items?\n   {names}\n   (y/n): ",
        "cancelled": "❌ Delete cancelled",
        "invalid_cmd": "❌ Unknown command",
        "press_enter": "\n(Press Enter to continue...)"
    }
}

def t(key, **kwargs):
    text = texts[lang].get(key, key)
    if kwargs:
        return text.format(**kwargs)
    return text

def clear_screen():
    os.system('clear')

def format_size(size_in_bytes):
    return f"{size_in_bytes / 1024:.1f}"

def main():
    global lang
    
    clear_screen()
    while True:
        choice = input(t("choose_lang")).strip().lower()
        if choice == 't':
            lang = 'th'
            break
        elif choice == 'e':
            lang = 'en'
            break
        else:
            print(t("invalid_lang"))

    current_dir = os.getcwd()

    while True:
        clear_screen()
        print(t("title"))
        print(t("app_name"))
        print(t("title"))
        print(t("current_path", path=current_dir))
        print(t("title"))
        print(t("commands"))
        print(t("title"))

        try:
            items = os.listdir(current_dir)
        except PermissionError:
            print("❌ Permission denied to read this folder.")
            input(t("press_enter"))
            current_dir = os.path.dirname(current_dir)
            continue

        dirs = []
        files = []
        
        for item in items:
            full_path = os.path.join(current_dir, item)
            if os.path.isdir(full_path):
                dirs.append(item)
            else:
                files.append(item)
                
        dirs.sort()
        files.sort()

        display_list = []
        counter = 1

        # แสดงโฟลเดอร์ก่อน
        for d in dirs:
            print(t("dir_item", num=counter, name=d))
            display_list.append(d)
            counter += 1
            
        # แสดงไฟล์
        for f in files:
            full_path = os.path.join(current_dir, f)
            try:
                size = os.path.getsize(full_path)
                print(t("file_item", num=counter, name=f, size=format_size(size)))
            except:
                print(f" [{counter:02d}] 📄 {f} (Size N/A)")
            display_list.append(f)
            counter += 1

        if not items:
            print(t("empty"))

        print(t("title"))

        user_input = input(t("prompt")).strip()

        if user_input.lower() == 'q':
            clear_screen()
            print("\nปิดโปรแกรม File Explorer เรียบร้อยครับ! 👋\n")
            break
            
        elif user_input == '0':
            parent = os.path.dirname(current_dir)
            if parent != current_dir: 
                current_dir = parent
                
        elif user_input.startswith("mkdir "):
            folder_name = user_input[6:].strip()
            if folder_name:
                try:
                    os.makedirs(os.path.join(current_dir, folder_name), exist_ok=False)
                    print(t("created", name=folder_name))
                except Exception:
                    print(t("mkdir_fail"))
                time.sleep(1.5)
                
        elif user_input.startswith("rm "):
            # ดึงตัวเลขทั้งหมดที่คั่นด้วยช่องว่างออกมา
            args = user_input[3:].strip().split()
            targets = []
            
            for arg in args:
                if arg.isdigit():
                    num = int(arg)
                    if 1 <= num <= len(display_list):
                        targets.append(display_list[num - 1])
            
            if not targets:
                print(t("not_found"))
                time.sleep(1.5)
                continue
                
            # ยืนยันการลบครั้งเดียวสำหรับทุกรายการ
            target_names_str = ", ".join(targets)
            confirm = input(t("confirm_del_multi", names=target_names_str)).strip().lower()
            
            if confirm == 'y':
                for target_name in targets:
                    target_path = os.path.join(current_dir, target_name)
                    try:
                        if os.path.isdir(target_path):
                            os.rmdir(target_path) # ลบโฟลเดอร์ (ต้องว่าง)
                        else:
                            os.remove(target_path) # ลบไฟล์
                        print(t("deleted", name=target_name))
                    except OSError:
                        # ถ้าลบไม่ได้ (เช่น โฟลเดอร์ไม่ว่าง) ให้แจ้งเตือนแล้วข้ามไป
                        print(f"❌ {target_name}: {t('delete_fail')}")
                time.sleep(2)
            else:
                print(t("cancelled"))
                time.sleep(1.5)
                
        elif user_input.isdigit():
            num_to_open = int(user_input)
            if 1 <= num_to_open <= len(display_list):
                target_name = display_list[num_to_open - 1]
                target_path = os.path.join(current_dir, target_name)
                if os.path.isdir(target_path):
                    current_dir = target_path
                else:
                    print(f"\n📄 File: {target_name}")
                    print(f"📦 Size: {format_size(os.path.getsize(target_path))} KB")
                    input(t("press_enter"))
            else:
                print(t("not_found"))
                time.sleep(1.5)
        else:
            print(t("invalid_cmd"))
            time.sleep(1.5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋\n")
