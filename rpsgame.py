import random
import os

# 1. ระบบเลือกภาษา (กฎเหล็ก)
lang = ""
while lang not in ["1", "2"]:
    os.system("clear")
    print("--- เลือกภาษา / Select Language ---")
    print("1. ภาษาไทย")
    print("2. English")
    lang = input("เลือก / Choose: ")

if lang == "1":
    msg_win = "🎉 คุณชนะ!"
    msg_lose = "💀 คุณแพ้!"
    msg_draw = "🤝 เสมอ!"
    msg_prompt = "เลือก (r=ค้อน, p=กระดาษ, s=กรรไกร, q=ออก): "
    msg_score = "คะแนน -> คุณ: {} | คอมพิวเตอร์: {}"
    msg_invalid = "❌ พิมพ์ไม่ถูกต้อง กรุณาลองใหม่"
    msg_bye = "ขอบคุณที่เล่นครับ บายๆ"
else:
    msg_win = "🎉 You win!"
    msg_lose = "💀 You lose!"
    msg_draw = "🤝 Draw!"
    msg_prompt = "Choose (r=rock, p=paper, s=scissors, q=quit): "
    msg_score = "Score -> You: {} | Computer: {}"
    msg_invalid = "❌ Invalid input, try again."
    msg_bye = "Thanks for playing. Bye!"

# 2. ตัวแปรเก็บคะแนน
player_score = 0
bot_score = 0

# 3. ลูปหลักของเกม
while True:
    os.system("clear")
    print("======================================")
    print(msg_score.format(player_score, bot_score))
    print("======================================")
    
    # รับค่าจากผู้เล่น
    p_choice = input(msg_prompt).strip().lower()
    
    # ออกจากเกม
    if p_choice == 'q':
        print("\n" + msg_bye)
        break
        
    # เช็กว่าพิมพ์ถูกไหม
    if p_choice not in ['r', 'p', 's']:
        print("\n" + msg_invalid)
        input("(กด Enter เพื่อไปต่อ...)")
        continue

    # คอมพิวเตอร์สุ่มเลือก
    c_choice = random.choice(['r', 'p', 's'])
    
    print("\nคุณเลือก: {} | คอมเลือก: {}".format(p_choice, c_choice))
    
    # ตัดสินแพ้ชนะ
    if p_choice == c_choice:
        print(msg_draw)
    elif (p_choice == 'r' and c_choice == 's') or \
         (p_choice == 'p' and c_choice == 'r') or \
         (p_choice == 's' and c_choice == 'p'):
        print(msg_win)
        player_score += 1
    else:
        print(msg_lose)
        bot_score += 1
        
    input("\n(กด Enter เพื่อเล่นต่อ...)")
