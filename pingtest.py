import os
import sys
import time

# --- ระบบจัดการภาษา (Language System) ---
lang = "th"

texts = {
    "th": {
        "choose_lang": "🌐 NETWORK PING TESTER\n\nเลือกภาษา / Select Language:\nพิมพ์ 't' สำหรับภาษาไทย\nพิมพ์ 'e' สำหรับ English\nเลือก: ",
        "invalid_lang": "❌ กรุณาพิมพ์ 't' หรือ 'e' เท่านั้น",
        "title": "=========================================\n       📡 NETWORK PING TESTER 📡         \n=========================================",
        "hint": " พิมพ์หมายเลข IP หรือชื่อเว็บไซต์\n (เช่น 8.8.8.8, google.com, 192.168.1.1)\n หรือพิมพ์ 'q' เพื่อออกจากโปรแกรม",
        "prompt": "\n Target > ",
        "testing": "   🌐 กำลังทดสอบเชื่อมต่อ: {host}",
        "success": " ✅ ผลลัพธ์: เชื่อมต่อสำเร็จ! (ออนไลน์)",
        "fail": " ❌ ผลลัพธ์: เชื่อมต่อไม่ได้! (ออฟไลน์/ไม่มีเน็ต)",
        "exit": "\nปิดโปรแกรม Tester เรียบร้อยครับ! 👋",
        "press_enter": "\n (กด Enter เพื่อกลับไปหน้าเมนู...)"
    },
    "en": {
        "choose_lang": "🌐 NETWORK PING TESTER\n\nSelect Language / เลือกภาษา:\nType 't' for Thai\nType 'e' for English\nChoose: ",
        "invalid_lang": "❌ Please type only 't' or 'e'",
        "title": "=========================================\n       📡 NETWORK PING TESTER 📡         \n=========================================",
        "hint": " Enter IP address or website name\n (e.g., 8.8.8.8, google.com, 192.168.1.1)\n or type 'q' to exit",
        "prompt": "\n Target > ",
        "testing": "   🌐 Testing connection to: {host}",
        "success": " ✅ Result: Connection successful! (Online)",
        "fail": " ❌ Result: Connection failed! (Offline/No internet)",
        "exit": "\nTester closed successfully! 👋",
        "press_enter": "\n (Press Enter to return to menu...)"
    }
}

def t(key, **kwargs):
    text = texts[lang].get(key, key)
    if kwargs:
        return text.format(**kwargs)
    return text

# -----------------------------------------

def clear_screen():
    os.system('clear')

def ping_host(host):
    clear_screen()
    print("=========================================")
    print(t("testing", host=host))
    print("=========================================\n")
    
    # ยิง Ping 4 ครั้ง
    response = os.system(f"ping -c 4 {host} > /dev/null 2>&1")
    
    print("=========================================")
    if response == 0:
        print(t("success"))
    else:
        print(t("fail"))
    print("=========================================")

def main():
    global lang
    
    clear_screen()
    # --- เลือกภาษา ---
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

    # --- ลูปหลัก ---
    while True:
        clear_screen()
        print(t("title"))
        print(t("hint"))
        print("=========================================")
        
        target = input(t("prompt")).strip()
        
        if target.lower() == 'q':
            print(t("exit"))
            break
        elif target == "":
            continue
        else:
            ping_host(target)
            input(t("press_enter"))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋\n")
