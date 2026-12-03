import os
import time
import sys

def clear_screen():
    os.system('clear')

def type_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

TEXTS = {
    "th": {
        "lang_title": "--- กรุณาเลือกภาษา / Select Language ---",
        "bios_header": "======================================================\n  KORNENGEL BIOS v3.1 (C) 2026 Kornengel Corp.\n======================================================",
        "cpu_info": "  CPU: กำลังเช็ค",
        "testing_ram": "  กำลังทดสอบหน่วยความจำ... 1536 MB OK",
        "detecting_disk": "  ตรวจพบดิสก์: KORNENGEL-SSD 128GB",
        "press_del": "  Press DEL to enter SETUP, F12 for Boot Menu",
        "boot_menu_title": "--- เมนูเลือกบูต (Boot Menu) ---",
        "opt_1": "  1. Kornengel OS",
        "opt_2": "  2. Windows 3",
        "opt_3": "  3. Linux",
        "opt_4": "  4. ปิดเครื่อง (Shutdown)",
        "prompt_choice": "  เลือกหมายเลขเพื่อบูตระบบ (1-4): ",
        "booting": "กำลังบูต {}...",
        "not_found": "\n[!] ไม่พบไฟล์ {}. กรุณาตรวจสอบว่าไฟล์อยู่ในโฟลเดอร์เดียวกัน",
        "return_prompt": "\n(กด Enter เพื่อกลับไปที่หน้า BIOS)",
        "shutdown_msg": "ระบบกำลังปิดตัวลง... Goodbye!",
        "invalid": "\n[!] ตัวเลือกไม่ถูกต้อง กรุณาลองใหม่",
        "loading": "กำลังโหลดข้อมูลจากดิสก์..."
    },
    "en": {
        "lang_title": "--- Select Language / กรุณาเลือกภาษา ---",
        "bios_header": "======================================================\n  KORNENGEL BIOS v3.1 (C) 2026 Kornengel Corp.\n======================================================",
        "cpu_info": "  CPU: Samsung Exynos 7580 @ 1.5GHz",
        "testing_ram": "  Testing Memory... 1536 MB OK",
        "detecting_disk": "  Detecting Primary Master: KORNENGEL-SSD 128GB",
        "press_del": "  Press DEL to enter SETUP, F12 for Boot Menu",
        "boot_menu_title": "--- Boot Menu ---",
        "opt_1": "  1. Kornengel OS",
        "opt_2": "  2. Windows 3",
        "opt_3": "  3. Linux",
        "opt_4": "  4. Shutdown",
        "prompt_choice": "  Select an option to boot (1-4): ",
        "booting": "Booting {}...",
        "not_found": "\n[!] File {} not found. Make sure it's in the same folder.",
        "return_prompt": "\n(Press Enter to return to BIOS Menu)",
        "shutdown_msg": "Shutting down... Goodbye!",
        "invalid": "\n[!] Invalid choice. Try again.",
        "loading": "Loading data from disk..."
    }
}

def show_bios_boot(lang_txt):
    clear_screen()
    print(lang_txt["bios_header"])
    print(lang_txt["cpu_info"])
    print("------------------------------------------------------")
    time.sleep(0.3)
    type_print(lang_txt["testing_ram"])
    time.sleep(0.3)
    type_print(lang_txt["detecting_disk"])
    time.sleep(0.3)
    print("------------------------------------------------------")
    print(lang_txt["press_del"])
    print("======================================================")
    time.sleep(1)

def show_boot_menu(lang_txt):
    clear_screen()
    print(lang_txt["loading"])
    for i in range(0, 101, 25):
        sys.stdout.write(f"\r[{'#' * (i//10)}{' ' * (10 - i//10)}] {i}%")
        sys.stdout.flush()
        time.sleep(0.2)
    print("\n\n")
    
    print("======================================================")
    print(f"  {lang_txt['boot_menu_title']}")
    print("======================================================")
    print(lang_txt["opt_1"])
    print(lang_txt["opt_2"])
    print(lang_txt["opt_3"])
    print(lang_txt["opt_4"])
    print("======================================================")

def main():
    clear_screen()
    print(TEXTS["th"]["lang_title"])
    print("1. ภาษาไทย")
    print("2. English")
    
    lang_choice = ""
    # ล้างช่องว่างด้วย .strip() เพื่อป้องกันการพิมพ์ผิด
    while lang_choice.strip() not in ["1", "2"]:
        lang_choice = input("เลือก / Choose: ")
    
    lang = "th" if lang_choice.strip() == "1" else "en"
    t = TEXTS[lang]

    while True:
        show_bios_boot(t)
        show_boot_menu(t)
        
        # เพิ่ม .strip() ตรงนี้เพื่อล้างช่องว่างที่อาจจะติดมา
        choice = input(t["prompt_choice"]).strip()

        if choice in ["1", "2", "3"]:
            if choice == "1":
                os_name, script_file = "Kornengel OS", "kornengelOS.py"
            elif choice == "2":
                os_name, script_file = "Windows 3", "win3.py"
            elif choice == "3":
                os_name, script_file = "Linux", "linux.py"

            clear_screen()
            print(t["booting"].format(os_name))
            time.sleep(1)

            if os.path.exists(script_file):
                os.system(f"python {script_file}")
            else:
                print(t["not_found"].format(script_file))
            
            input(t["return_prompt"])

        elif choice == "4":
            clear_screen()
            print(t["shutdown_msg"])
            time.sleep(1)
            sys.exit() # <--- ใช้ sys.exit() เพื่อบังคับปิดโปรแกรมจริงๆ ไม่ให้วนลูป

        else:
            print(t["invalid"])
            time.sleep(1)

if __name__ == "__main__":
    main()
