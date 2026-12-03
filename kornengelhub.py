import os
import sys
import time
import socket
import subprocess

def clear_screen():
    os.system('clear')

def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def get_python_files():
    # สแกนหาไฟล์ .py ทั้งหมดในโฟลเดอร์ปัจจุบัน
    files = [f for f in os.listdir('.') if f.endswith('.py') and f != 'kornengelhub.py']
    files.sort() # เรียงตามตัวอักษร
    return files

def main():
    while True:
        clear_screen()
        print("\033[96m====================================================\033[0m")
        print("\033[93m       🚀 KORNENGEL AUTO HUB v2.0 🚀               \033[0m")
        print("\033[96m====================================================\033[0m")
        print(f" 🌐 IP Address: {get_ip()}")
        print(f" 🕒 เวลาปัจจุบัน: {time.strftime('%H:%M:%S')}")
        print("\033[96m====================================================\033[0m")
        
        # ดึงรายชื่อไฟล์ .py ทั้งหมด
        py_files = get_python_files()
        
        if not py_files:
            print(" ❌ ไม่พบไฟล์ .py ในโฟลเดอร์นี้เลย!")
        else:
            for i, file in enumerate(py_files, 1):
                # โชว์ชื่อไฟล์แบบไม่มี .py
                display_name = file[:-3].replace('_', ' ').title()
                print(f"\033[92m [{i:02d}]\033[0m 🐍 {display_name}")
        
        print("\033[96m====================================================\033[0m")
        print("\033[91m [q]\033[0m ❌ ออกจากโปรแกรม")
        print("\033[96m====================================================\033[0m")
        
        choice = input("\033[95m เลือกโปรเจกต์ (พิมพ์ตัวเลข หรือ q): \033[0m").strip().lower()

        if choice == 'q':
            print("\nปิดระบบ Hub เรียบร้อยครับ! 👋")
            break
            
        elif choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(py_files):
                selected_file = py_files[index]
                print(f"\n⏳ กำลังเปิด {selected_file}...")
                time.sleep(1)
                # สั่งรันโปรแกรมที่เลือก
                os.system(f'python {selected_file}')
            else:
                print("\n❌ ไม่มีหมายเลขนี้ในเมนูครับ!")
                time.sleep(1.5)
        else:
            print("\n❌ กรุณาพิมพ์ตัวเลขหรือ q เท่านั้น")
            time.sleep(1.5)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nปิดระบบกะทันหัน 👋\n")
