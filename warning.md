# ⚠️ คำเตือนสำคัญเรื่องสถาปัตยกรรม / Important Architecture Notice

## ไฟล์ที่ลงท้ายด้วย `_armv7`
ไฟล์ในโฟลเดอร์ Release นี้ เช่น
`hangman_armv7`, `dungeon_armv7`, `dungeon2d_armv7`, `xo_armv7`, `battleship_armv7`
**คอมไพล์สำหรับ Termux บน Android สถาปัตยกรรม ARMv7 (32-bit) เท่านั้น**
เช่น Samsung Galaxy J7 (2015) หรืออุปกรณ์ Android 6 รุ่นเก่า

## ❌ ไม่รองรับบนเครื่องต่อไปนี้
- **x86 / x86_64** (Windows, macOS, Linux PC ทั่วไป) → จะขึ้น `Exec format error` หรือรันไม่ได้
- **ARM64 (AArch64)** รุ่นใหม่ส่วนใหญ่ที่ไม่มี 32-bit compatibility libraries → อาจรันไม่ได้เช่นกัน

## ✅ วิธีใช้งานบน Termux (ARMv7)
```bash
chmod +x hangman_armv7
./hangman_armv7
