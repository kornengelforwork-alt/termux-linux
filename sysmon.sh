#!/data/data/com.termux/files/usr/bin/bash

# --- ระบบเลือกภาษา (กฎเหล็กข้อ 3) ---
clear
echo "======================================"
echo "  Select Language / เลือกภาษา"
echo "======================================"
echo "1. ภาษาไทย (Thai)"
echo "2. English"
read -p "Choose/เลือก (1/2): " lang_choice

# กำหนดตัวแปรข้อความตามภาษา
if [ "$lang_choice" == "1" ]; then
    L_TITLE="  ระบบตรวจสอบสถานะเครื่อง J7"
    L_TIME="เวลาปัจจุบัน:"
    L_UPTIME="ระยะเวลาที่เปิดเครื่อง:"
    L_RAM="หน่วยความจำ (RAM) แรม:"
    L_STORAGE="พื้นที่เก็บข้อมูล (Storage) SD Card/Internal:"
    L_REFRESH="(กด Enter เพื่อรีเฟรชข้อมูล หรือพิมพ์ q เพื่อออก)"
    L_TOTAL="ทั้งหมด:"
    L_USED="ใช้ไป:"
    L_FREE="เหลือ:"
else
    L_TITLE="  J7 System Monitor"
    L_TIME="Current Time:"
    L_UPTIME="Uptime:"
    L_RAM="Memory (RAM):"
    L_STORAGE="Storage:"
    L_REFRESH="(Press Enter to refresh, or type 'q' to quit)"
    L_TOTAL="Total:"
    L_USED="Used:"
    L_FREE="Free:"
fi

# --- ลูปหลักของ Dashboard ---
while true; do
    clear
    
    # ดึงข้อมูลเวลาและระยะเวลาการเปิดเครื่อง
    CURRENT_TIME=$(date +"%Y-%m-%d %H:%M:%S")
    UP_TIME=$(uptime | sed 's/.*up //' | sed 's/,  *[0-9]* users.*//')

    # ดึงข้อมูล RAM (หน่วยเป็น MB)
    MEM_TOTAL=$(free -m | awk '/Mem:/ {print $2}')
    MEM_USED=$(free -m | awk '/Mem:/ {print $3}')
    MEM_FREE=$(free -m | awk '/Mem:/ {print $4}')

    # ดึงข้อมูลพื้นที่เก็บข้อมูล (อิงจากโฟลเดอร์ Home ของ Termux)
    STORAGE_TOTAL=$(df -h $PREFIX | awk 'NR==2 {print $2}')
    STORAGE_USED=$(df -h $PREFIX | awk 'NR==2 {print $3}')
    STORAGE_FREE=$(df -h $PREFIX | awk 'NR==2 {print $4}')
    
    # ดึงอุณหภูมิ CPU (ถ้าระบบอ่านได้)
    CPU_TEMP=$(cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null)
    if [ -n "$CPU_TEMP" ]; then
        TEMP_C=$((CPU_TEMP / 1000)) # แปลงเป็นองศาเซลเซียส
        L_TEMP="CPU Temp: $TEMP_C °C"
    else
        L_TEMP="CPU Temp: N/A"
    fi

    # วาดหน้าจอ Dashboard
    echo "======================================================"
    echo "$L_TITLE"
    echo "======================================================"
    echo "$L_TIME $CURRENT_TIME"
    echo "$L_UPTIME $UP_TIME"
    echo "$L_TEMP"
    echo "------------------------------------------------------"
    echo "$L_RAM"
    echo "  $L_TOTAL ${MEM_TOTAL} MB | $L_USED ${MEM_USED} MB | $L_FREE ${MEM_FREE} MB"
    echo "------------------------------------------------------"
    echo "$L_STORAGE"
    echo "  $L_TOTAL ${STORAGE_TOTAL} | $L_USED ${STORAGE_USED} | $L_FREE ${STORAGE_FREE}"
    echo "======================================================"
    
    # รอรับคำสั่ง
    read -p "$L_REFRESH" action
    if [ "$action" == "q" ] || [ "$action" == "Q" ]; then
        echo "Exiting Dashboard..."
        break
    fi
done
