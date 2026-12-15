import os

def clear_screen():
    os.system('clear')

# --- กฎเหล็ก: ระบบเลือกภาษาก่อนใช้งาน ---
clear_screen()
print("--- Select Language / เลือกภาษา ---")
print("1. ภาษาไทย")
print("2. English")
lang = input("เลือก / Choose: ")
is_th = (lang == "1")

def t(th, en):
    return th if is_th else en

# --- ฟังก์ชันแปลงหน่วย ---
def convert_unit():
    clear_screen()
    print(t("=== 📏 เลือกหมวดหมู่ ===", "=== 📏 Select Category ==="))
    print(t("1. ความยาว (Length)", "1. Length"))
    print(t("2. น้ำหนัก (Weight)", "2. Weight"))
    print(t("3. การตวง/ปริมาตร (Volume)", "3. Volume"))
    print(t("4. อุณหภูมิ (Temperature)", "4. Temperature"))
    
    cat = input(t("เลือกหมวด (1-4): ", "Choose category (1-4): "))

    # --- หมวดความยาว ---
    if cat == "1":
        units = {"1": ("mm", 0.001), "2": ("cm", 0.01), "3": ("m", 1.0), 
                 "4": ("km", 1000.0), "5": ("inch", 0.0254), "6": ("ft", 0.3048), "7": ("yard", 0.9144)}
        clear_screen()
        print(t("=== 📐 แปลงความยาว ===", "=== 📐 Length Converter ==="))
        print("1. mm | 2. cm | 3. m | 4. km | 5. inch | 6. ft | 7. yard")
        
        try:
            u_from = input(t("จากหน่วย (1-7): ", "From unit (1-7): "))
            u_to = input(t("เป็นหน่วย (1-7): ", "To unit (1-7): "))
            val = float(input(t("ใส่ค่าที่ต้องการแปลง: ", "Enter value: ")))
            
            # แปลงเป็นเมตรก่อน แล้วค่อยแปลงเป็นหน่วยปลายทาง
            result = (val * units[u_from][1]) / units[u_to][1]
            print(t(f"\n✅ {val} {units[u_from][0]} = {result:.4f} {units[u_to][0]}", f"\n✅ {val} {units[u_from][0]} = {result:.4f} {units[u_to][0]}"))
        except (ValueError, KeyError):
            print(t("❌ ข้อมูลไม่ถูกต้อง!", "❌ Invalid input!"))
        input(t("\n(กด Enter เพื่อกลับ...)", "\n(Press Enter...)"))

    # --- หมวดน้ำหนัก ---
    elif cat == "2":
        units = {"1": ("mg", 0.000001), "2": ("g", 0.001), "3": ("kg", 1.0), "4": ("oz", 0.0283495), "5": ("lb", 0.453592)}
        clear_screen()
        print(t("=== ⚖️ แปลงน้ำหนัก ===", "=== ⚖️ Weight Converter ==="))
        print("1. mg | 2. g | 3. kg | 4. oz | 5. lb")
        
        try:
            u_from = input(t("จากหน่วย (1-5): ", "From unit (1-5): "))
            u_to = input(t("เป็นหน่วย (1-5): ", "To unit (1-5): "))
            val = float(input(t("ใส่ค่าที่ต้องการแปลง: ", "Enter value: ")))
            
            # แปลงเป็นกิโลกรัมก่อน แล้วค่อยแปลงเป็นหน่วยปลายทาง
            result = (val * units[u_from][1]) / units[u_to][1]
            print(t(f"\n✅ {val} {units[u_from][0]} = {result:.4f} {units[u_to][0]}", f"\n✅ {val} {units[u_from][0]} = {result:.4f} {units[u_to][0]}"))
        except (ValueError, KeyError):
            print(t("❌ ข้อมูลไม่ถูกต้อง!", "❌ Invalid input!"))
        input(t("\n(กด Enter เพื่อกลับ...)", "\n(Press Enter...)"))

    # --- หมวดการตวง ---
    elif cat == "3":
        units = {"1": ("ml", 0.001), "2": ("L", 1.0), "3": ("cup", 0.236588), "4": ("pint", 0.473176), "5": ("gallon", 3.78541)}
        clear_screen()
        print(t("=== 🧪 แปลงการตวง ===", "=== 🧪 Volume Converter ==="))
        print("1. ml | 2. L | 3. cup | 4. pint | 5. gallon")
        
        try:
            u_from = input(t("จากหน่วย (1-5): ", "From unit (1-5): "))
            u_to = input(t("เป็นหน่วย (1-5): ", "To unit (1-5): "))
            val = float(input(t("ใส่ค่าที่ต้องการแปลง: ", "Enter value: ")))
            
            # แปลงเป็นลิตรก่อน แล้วค่อยแปลงเป็นหน่วยปลายทาง
            result = (val * units[u_from][1]) / units[u_to][1]
            print(t(f"\n✅ {val} {units[u_from][0]} = {result:.4f} {units[u_to][0]}", f"\n✅ {val} {units[u_from][0]} = {result:.4f} {units[u_to][0]}"))
        except (ValueError, KeyError):
            print(t("❌ ข้อมูลไม่ถูกต้อง!", "❌ Invalid input!"))
        input(t("\n(กด Enter เพื่อกลับ...)", "\n(Press Enter...)"))

    # --- หมวดอุณหภูมิ ---
    elif cat == "4":
        clear_screen()
        print(t("=== 🌡️ แปลงอุณหภูมิ ===", "=== 🌡️ Temperature Converter ==="))
        print(t("1. C -> F", "1. C -> F"))
        print(t("2. F -> C", "2. F -> C"))
        
        try:
            t_type = input(t("เลือก (1-2): ", "Choose (1-2): "))
            val = float(input(t("ใส่ค่าอุณหภูมิ: ", "Enter temperature: ")))
            
            if t_type == "1":
                result = (val * 9/5) + 32
                print(t(f"\n✅ {val} °C = {result:.2f} °F", f"\n✅ {val} °C = {result:.2f} °F"))
            elif t_type == "2":
                result = (val - 32) * 5/9
                print(t(f"\n✅ {val} °F = {result:.2f} °C", f"\n✅ {val} °F = {result:.2f} °C"))
            else:
                print(t("❌ เลือกไม่ถูกต้อง", "❌ Invalid choice"))
        except ValueError:
            print(t("❌ ข้อมูลไม่ถูกต้อง!", "❌ Invalid input!"))
        input(t("\n(กด Enter เพื่อกลับ...)", "\n(Press Enter...)"))
    else:
        print(t("❌ เลือกหมวดไม่ถูกต้อง!", "❌ Invalid category!"))
        input(t("(กด Enter...)", "(Press Enter...)"))

# --- ลูปหลักของโปรแกรม ---
while True:
    clear_screen()
    print(t("=== 🛠️ โปรแกรมแปลงหน่วยอเนกประสงค์ ===", "=== 🛠️ Universal Unit Converter ==="))
    print(t("1. เริ่มแปลงหน่วย", "1. Convert"))
    print(t("2. ออกจากโปรแกรม", "2. Exit"))
    
    main_choice = input(t("เลือกเมนู: ", "Choose menu: "))
    
    if main_choice == "1":
        convert_unit()
    elif main_choice == "2":
        print(t("ออกจากโปรแกรม... บายบาย!", "Exiting... Bye!"))
        break
    else:
        print(t("❌ เลือกไม่ถูกต้อง!", "❌ Invalid choice!"))
        input(t("(กด Enter...)", "(Press Enter...)"))
