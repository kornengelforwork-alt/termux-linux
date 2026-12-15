#!/data/data/com.termux/files/usr/bin/bash

# --- กฎเหล็กข้อ 3: ระบบเลือกภาษา ---
clear
echo "======================================"
echo "  Select Language / เลือกภาษา"
echo "======================================"
echo "1. ภาษาไทย (Thai)"
echo "2. English"
read -p "Choose/เลือก (1/2): " lang

if [ "$lang" == "1" ]; then
    MSG_FETCH="กำลังดึงรายชื่อโปรเจกต์จาก GitHub..."
    MSG_NOTFOUND="ไม่พบโปรเจกต์ หรือเกิดข้อผิดพลาดในการเชื่อมต่อ"
    MSG_CLONE="กำลังโคลน:"
    MSG_SKIP="ข้าม (มีอยู่แล้ว):"
    MSG_DONE="✅ โคลนโปรเจกต์ทั้งหมดเสร็จสิ้น!"
else
    MSG_FETCH="Fetching repository list from GitHub..."
    MSG_NOTFOUND="No repositories found or connection error."
    MSG_CLONE="Cloning:"
    MSG_SKIP="Skipping (already exists):"
    MSG_DONE="✅ All projects cloned successfully!"
fi

# ชื่อผู้ใช้ GitHub ของคุณ
USERNAME="kornengelforwork-alt"

echo "$MSG_FETCH"

# ดึงข้อมูล JSON จาก GitHub API แล้วตัดเอาเฉพาะลิงก์ที่ใช้โคลน
# (ใช้ curl ซึ่งถ้าเครื่องยังไม่มี ต้องพิมพ์ apt install curl -y ก่อนนะครับ)
REPOS=$(curl -s "https://api.github.com/users/$USERNAME/repos?per_page=100" | grep '"clone_url":' | cut -d '"' -f 4)

if [ -z "$REPOS" ]; then
    echo "$MSG_NOTFOUND"
    exit 1
fi

# วนลูปโคลนทีละโปรเจกต์
for URL in $REPOS; do
    # ดึงชื่อโฟลเดอร์จาก URL (ตัดคำว่า .git ออก)
    DIR_NAME=$(basename "$URL" .git)
    
    if [ -d "$DIR_NAME" ]; then
        echo "⏩ $MSG_SKIP $DIR_NAME"
    else
        echo "⬇️ $MSG_CLONE $DIR_NAME"
        git clone "$URL"
    fi
done

echo "======================================"
echo "$MSG_DONE"
