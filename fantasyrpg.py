import os
import time
import random

def clear():
    os.system('clear')

# --- กฎเหล็ก: ระบบเลือกภาษา ---
clear()
print("--- Select Language / เลือกภาษา ---")
print("1. ภาษาไทย")
print("2. English")
lang = input("เลือก / Choose: ")

is_th = (lang == "1")

def t(th, en):
    return th if is_th else en

# --- ตัวแปรสถานะผู้เล่น ---
player = {
    "hp": 100,
    "max_hp": 100,
    "atk": 15,
    "level": 1,
    "exp": 0,
    "exp_to_next_level": 50, # เริ่มต้นที่ 50
    "gold": 0,
    "potions": 2
}

def show_status():
    print("======================================")
    print(t(f"❤️ เลือด: {player['hp']}/{player['max_hp']} | ⚔️ พลังโจมตี: {player['atk']}", 
            f"❤️ HP: {player['hp']}/{player['max_hp']} | ⚔️ ATK: {player['atk']}"))
    print(t(f"⭐ เลเวล: {player['level']} | ✨ EXP: {player['exp']}/{player['exp_to_next_level']} | 🧪 ยา: {player['potions']} | 💰 เงิน: {player['gold']}",
            f"⭐ LVL: {player['level']} | ✨ EXP: {player['exp']}/{player['exp_to_next_level']} | 🧪 Potions: {player['potions']} | 💰 Gold: {player['gold']}"))
    print("======================================")

def level_up():
    player["level"] += 1
    player["max_hp"] += 15
    player["hp"] = player["max_hp"]
    player["atk"] += 4
    player["exp"] -= player["exp_to_next_level"]
    
    # เอา EXP ที่ต้องใช้ในเลเวลถัดไปคูณสอง
    player["exp_to_next_level"] *= 2 
    
    print(t(f"✨✨ ยินดีด้วย! คุณอัปเลเวลเป็น {player['level']}! (EXP ที่ต้องใช้เลเวลต่อไป: {player['exp_to_next_level']}) ✨✨", 
            f"✨✨ Level Up to {player['level']}! (Next level requires: {player['exp_to_next_level']} EXP) ✨✨"))
    time.sleep(1.5)

def battle(monster_name_th, monster_name_en, monster_hp, monster_atk, monster_exp):
    m_name = monster_name_th if is_th else monster_name_en
    print(t(f"\n⚠️ คุณเจอ {m_name}! (เลือด: {monster_hp}) ⚠️", 
            f"\n⚠️ You encountered a {m_name}! (HP: {monster_hp}) ⚠️"))
    
    while monster_hp > 0 and player["hp"] > 0:
        print(t("\n1. โจมตี (K) | 2. กินยา (L) | 3. หนี (J)", 
                "\n1. Attack (K) | 2. Use Potion (L) | 3. Flee (J)"))
        action = input(t("เลือก: ", "Choose: ")).lower()
        
        if action in ['1', 'k']:
            dmg = random.randint(8, player["atk"] + 5)
            monster_hp -= dmg
            print(t(f"⚔️ คุณโจมตี {dmg} หน่วย!", f"⚔️ You dealt {dmg} damage!"))
        elif action in ['2', 'l']:
            if player["potions"] > 0:
                player["hp"] = min(player["max_hp"], player["hp"] + 30)
                player["potions"] -= 1
                print(t("🧪 คุณกินยา ฟื้นฟู 30 HP!", "🧪 You drank a potion, restored 30 HP!"))
            else:
                print(t("❌ คุณไม่มียาแล้ว!", "❌ You have no potions left!"))
                continue
        elif action in ['3', 'j']:
            if random.random() < 0.4:
                print(t("🏃 คุณวิ่งหนีสำเร็จ!", "🏃 You fled successfully!"))
                return False
            else:
                print(t("❌ หนีไม่สำเร็จ!", "❌ Failed to flee!"))
        else:
            print(t("❌ เลือกไม่ถูกต้อง!", "❌ Invalid choice!"))
            continue

        if monster_hp > 0:
            m_dmg = random.randint(10, monster_atk)
            player["hp"] -= m_dmg
            print(t(f"💥 {m_name} โจมตีคุณ {m_dmg} หน่วย!", f"💥 {m_name} attacked you for {m_dmg}!"))
            
    if player["hp"] <= 0:
        return "dead"
    
    print(t(f"🎉 คุณปราบ {m_name} ได้!", f"🎉 You defeated the {m_name}!"))
    player["exp"] += monster_exp
    gold_drop = random.randint(10, 30)
    player["gold"] += gold_drop
    print(t(f"💰 ได้รับ {gold_drop} Gold และ {monster_exp} EXP", f"💰 Got {gold_drop} Gold and {monster_exp} EXP"))
    
    # ใช้ While loop เผื่อ EXP ทะลุหลายเลเวลในครั้งเดียว
    while player["exp"] >= player["exp_to_next_level"]:
        level_up()
    return True

# --- ลูปเกมหลัก ---
clear()
print(t("=== 🐉 มหากาพย์ผจญภัยแฟนตาซี (โหมดโหด) ===", "=== 🐉 Fantasy RPG Adventure (Hard Mode) ==="))
print(t("หมู่บ้านกำลังถูกคุกคาม! จงไปปราบมังกรซะ!", "The village is under threat! Slay the dragon!"))
input(t("(กด Enter เพื่อเริ่ม...)", "(Press Enter to start...)"))

game_over = False
win_game = False

while not game_over and not win_game:
    clear()
    show_status()
    print(t("\n📍 คุณอยู่ที่ทางแยกกลางหมู่บ้าน", "\n📍 You are at the village crossroads"))
    print(t("1. 🌲 เข้าป่ามืด (หามอนสเตอร์เก็บเลเวล)", "1. 🌲 Enter Dark Forest (Grind monsters)"))
    print(t("2. ⛲ พักผ่อนที่บ่อน้ำพุ (ฟื้นฟูเลือด)", "2. ⛲ Rest at fountain (Restore HP)"))
    print(t("3. 🐉 มุ่งหน้าสู่ถ้ำมังกร (สู้บอส!)", "3. 🐉 Head to Dragon Cave (Boss!)"))
    print(t("4. ❌ ออกจากเกม", "4. ❌ Quit game"))
    
    choice = input(t("เลือกเส้นทาง: ", "Choose your path: "))
    
    if choice == "1":
        clear()
        print(t("คุณเดินเข้าสู่ป่ามืด...", "You enter the dark forest..."))
        time.sleep(1)
        event = random.randint(1, 100)
        if event <= 50:
            battle("ก็อบลิน", "Goblin", 50, 15, 30)
        elif event <= 80:
            battle("หมาป่าปีศาจ", "Dire Wolf", 80, 20, 45)
        elif event <= 95:
            battle("ออร์คหัวโหด", "Orc Brute", 120, 25, 70)
        else:
            found_gold = random.randint(20, 50)
            player["gold"] += found_gold
            print(t(f"🎁 คุณเจอหีบสมบัติ! ได้รับ {found_gold} Gold", f"🎁 Found a chest! Got {found_gold} Gold"))
        
        if player["hp"] <= 0:
            game_over = True
            
    elif choice == "2":
        clear()
        if player["hp"] >= player["max_hp"]:
            print(t("❤️ เลือดคุณเต็มอยู่แล้ว!", "❤️ Your HP is already full!"))
        else:
            player["hp"] = min(player["max_hp"], player["hp"] + 50)
            print(t("⛲ คุณพักผ่อนและฟื้นฟู ?? HP!", "⛲ You rest and restored ??  HP!"))
        time.sleep(1.5)
        
    elif choice == "3":
        clear()
        print(t("คุณมาถึงหน้าถ้ำมังกร... ลมร้อนพัดออกมาจากถ้ำ!", "You arrive at the dragon's cave... Hot air blows out!"))
        input(t("(กด Enter เพื่อท้าสู้...)", "(Press Enter to challenge...)"))
        
        # บอสไฟนอล
        result = battle("มังกรเพลิง", "Fire Dragon", 400, 45, 150)
        if result == "dead":
            game_over = True
        elif result == True:
            win_game = True
            
    elif choice == "4":
        game_over = True
        print(t("คุณกลับบ้าน...", "You go home..."))
        time.sleep(1)

# --- สรุปผล ---
clear()
if player["hp"] <= 0:
    print(t("💀 คุณพ่ายแพ้และสิ้นใจในสนามรบ... GAME OVER 💀", "💀 You have fallen in battle... GAME OVER 💀"))
elif win_game:
    print(t("🎉🎉🎉 คุณปราบมังกรสำเร็จและกลายเป็นวีรบุรุษของหมู่บ้าน! 🎉🎉🎉", "🎉🎉🎉 You slew the dragon and became the hero! 🎉🎉🎉"))
    print(t(f"🏆 สรุป: เลเวล {player['level']} | เงิน {player['gold']} Gold", f"🏆 Summary: Level {player['level']} | {player['gold']} Gold"))
else:
    print(t("👋 ออกจากเกมแล้ว ขอบคุณที่เล่นครับ", "👋 Game exited. Thanks for playing."))
