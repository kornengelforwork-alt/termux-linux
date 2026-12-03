#include <iostream>
#include <string>
#include <cstdlib>
#include <ctime>
#include <unistd.h>
#include <termios.h>

using namespace std;

// ฟังก์ชันรับปุ่มกดทันที (ไม่ต้อง Enter)
char getch() {
    char buf = 0;
    struct termios old = {0};
    if (tcgetattr(0, &old) < 0) perror("tcsetattr()");
    old.c_lflag &= ~ICANON;
    old.c_lflag &= ~ECHO;
    old.c_cc[VMIN] = 1;
    old.c_cc[VTIME] = 0;
    if (tcsetattr(0, TCSANOW, &old) < 0) perror("tcsetattr ICANON");
    if (read(0, &buf, 1) < 0) perror("read()");
    old.c_lflag |= ICANON;
    old.c_lflag |= ECHO;
    if (tcsetattr(0, TCSADRAIN, &old) < 0) perror("tcsetattr ~ICANON");
    return buf;
}

void clearScreen() { system("clear"); }

void drawProgressBar(int current, int target) {
    int barWidth = 20;
    float progress = (float)current / target;
    int pos = barWidth * progress;
    cout << "[";
    for (int i = 0; i < barWidth; ++i) {
        if (i < pos) cout << "=";
        else if (i == pos) cout << ">";
        else cout << " ";
    }
    cout << "] " << int(progress * 100.0) << "% (ชั้น " << current << "/" << target << ")\n";
}

int main() {
    clearScreen();
    cout << "--- Select Language / เลือกภาษา ---\n1. ภาษาไทย\n2. English\nเลือก / Choose: ";
    int lang;
    cin >> lang;
    bool isThai = (lang == 1);

    clearScreen();
    cout << "--- เลือกโหมดความยาก / Select Difficulty ---\n";
    cout << "1. ง่าย (Easy) - 20 ชั้น\n";
    cout << "2. ธรรมดา (Normal) - 50 ชั้น\n";
    cout << "3. ยาก (Hard) - 100 ชั้น\n";
    cout << "4. ยากมาก (Very Hard) - 200 ชั้น\n";
    cout << "เลือก / Choose: ";
    int diff;
    cin >> diff;
    cin.ignore(); // เคลียร์ Buffer

    srand(time(0));
    int hp = 200;
    int potions = 5;
    int gold = 0;
    int steps = 0;
    int targetDepth = 40;
    bool gameOver = false;
    bool bossDefeated = false;

    if (diff == 1) targetDepth = 20;
    else if (diff == 2) targetDepth = 50;
    else if (diff == 3) targetDepth = 100;
    else if (diff == 4) targetDepth = 200;

    clearScreen();
    if (isThai) {
        cout << "=== 🗡️ เกมผจญภัยดันเจี้ยน 2D ===\n";
        cout << "คุณตกลงไปในดันเจี้ยนลึก " << targetDepth << " ชั้น!\n";
        cout << "กดปุ่มเพื่อเดิน: W(หน้า) A(ซ้าย) S(ถอย) D(ขวา) H(กินยา) Q(ออก)\n";
        cout << "\n(กดปุ่มใดก็ได้เพื่อเริ่ม...)\n";
    } else {
        cout << "=== 🗡️ 2D Dungeon Adventure ===\n";
        cout << "You fell into a " << targetDepth << "-floor dungeon!\n";
        cout << "Move: W(Forward) A(Left) S(Back) D(Right) H(Heal) Q(Quit)\n";
        cout << "\n(Press any key to start...)\n";
    }
    getch();

    while (true) {
        clearScreen();
        if (isThai) {
            cout << "❤️ เลือด: " << hp << "/200 | 🧪 ยา: " << potions << " | 💰 เงิน: " << gold << "\n";
            drawProgressBar(steps, targetDepth);
            cout << "กด W(หน้า) A(ซ้าย) S(ถอย) D(ขวา) H(กินยา) Q(ออก)\n";
        } else {
            cout << "❤️ HP: " << hp << "/200 | 🧪 Potions: " << potions << " | 💰 Gold: " << gold << "\n";
            drawProgressBar(steps, targetDepth);
            cout << "Press W(Forward) A(Left) S(Back) D(Right) H(Heal) Q(Quit)\n";
        }

        char key = tolower(getch());

        if (key == 'q') {
            if (isThai) cout << "\nขี้เกียจผจญภัยแล้วเหรอ? บายบาย!\n";
            else cout << "\nTired of adventuring? Bye!\n";
            break;
        }
        else if (key == 'h') {
            if (potions > 0) {
                if (hp >= 200) {
                    if (isThai) cout << "\n❤️ เลือดคุณเต็มอยู่แล้ว!\n";
                    else cout << "\n❤️ Your HP is already full!\n";
                } else {
                    hp = min(200, hp + 50);
                    potions--;
                    if (isThai) cout << "\n🧪 กินยา ฟื้นฟู 50 HP!\n";
                    else cout << "\n🧪 Drank potion, restored 50 HP!\n";
                }
            } else {
                if (isThai) cout << "\n❌ ยาหมดแล้ว!\n";
                else cout << "\n❌ No potions left!\n";
            }
            usleep(1000000);
        }
        else if (key == 'w' || key == 'a' || key == 's' || key == 'd') {
            steps++;
            
            // --- บอสประจำชั้น ---
            if (steps == targetDepth - 1 && !bossDefeated) {
                int boss_hp, boss_atk;
                if (diff == 1) { boss_hp = 100; boss_atk = 15; }
                else if (diff == 2) { boss_hp = 250; boss_atk = 30; }
                else if (diff == 3) { boss_hp = 400; boss_atk = 45; }
                else { boss_hp = 600; boss_atk = 60; }

                clearScreen();
                if (isThai) cout << "🚨🚨🚨 บอสยามเฝ้าดันเจี้ยนปรากฏตัว! (เลือด: " << boss_hp << ") 🚨🚨🚨\n";
                else cout << "🚨🚨🚨 Dungeon Boss appeared! (HP: " << boss_hp << ") 🚨🚨🚨\n";
                
                while (boss_hp > 0 && hp > 0) {
                    if (isThai) cout << "\n❤️ เลือดคุณ: " << hp << " | 🧪 ยา: " << potions << "\nกด K(โจมตี) J(หนี 30%) L(กินยา): ";
                    else cout << "\n❤️ Your HP: " << hp << " | 🧪 Potions: " << potions << "\nPress K(Attack) J(Flee 30%) L(Heal): ";
                    
                    char c_key = tolower(getch());
                    cout << "\n";

                    if (c_key == 'k') {
                        int dmg = rand() % 21 + 20;
                        boss_hp -= dmg;
                        if (isThai) cout << "⚔️ คุณโจมตี " << dmg << " หน่วย!\n";
                        else cout << "⚔️ You dealt " << dmg << " damage!\n";
                    } 
                    else if (c_key == 'j') {
                        if (rand() % 100 < 30) {
                            if (isThai) cout << "🏃 คุณถอยหนีบอสออกมาได้! (ต้องเดิน W ไปสู้ใหม่อีกครั้ง)\n";
                            else cout << "🏃 You fled from the boss!\n";
                            usleep(1500000);
                            steps--; // ถอยหลังเพื่อไม่ให้ชนบอสซ้ำ
                            break;
                        } else {
                            if (isThai) cout << "❌ บอสไม่ให้หนี!\n";
                            else cout << "❌ Cannot escape!\n";
                        }
                    }
                    else if (c_key == 'l') {
                        if (potions > 0) {
                            hp = min(200, hp + 50);
                            potions--;
                            if (isThai) cout << "🧪 กินยา ฟื้นฟู 50 HP!\n";
                            else cout << "🧪 Drank potion, restored 50 HP!\n";
                        } else {
                            if (isThai) cout << "❌ ยาหมดแล้ว!\n";
                            else cout << "❌ No potions left!\n";
                            continue;
                        }
                    } else continue;

                    if (boss_hp > 0) {
                        hp -= boss_atk;
                        if (isThai) cout << "💥 บอสโจมตี " << boss_atk << " หน่วย!\n";
                        else cout << "💥 Boss attacked for " << boss_atk << "!\n";
                        usleep(500000);
                    }
                }

                if (hp <= 0) { gameOver = true; break; }
                if (boss_hp > 0) continue; // ถ้าหนีสำเร็จ ให้ข้ามไปลูปถัดไป

                bossDefeated = true;
                gold += 500;
                if (isThai) cout << "🎉 คุณปราบบอสได้! ทางออกอยู่ตรงหน้าแล้ว (ได้รับ 500 Gold)\n(กดปุ่มใดก็ได้เพื่อไปต่อ...)";
                else cout << "🎉 Boss defeated! Exit is near (Got 500 Gold)\n(Press any key...)";
                getch();
                continue;
            }

            // --- ชนะเกม ---
            if (steps >= targetDepth) {
                clearScreen();
                if (isThai) {
                    cout << "🎉🎉🎉 คุณหาทางออกจากดันเจี้ยนได้สำเร็จ! 🎉🎉🎉\n";
                    cout << "- เงินที่เก็บได้: " << gold << " Gold\n- เลือดที่เหลือ: " << hp << " HP\n";
                } else {
                    cout << "🎉🎉🎉 You found the exit! 🎉🎉🎉\n";
                    cout << "- Gold collected: " << gold << "\n- HP remaining: " << hp << "\n";
                }
                usleep(3000000);
                break;
            }

            // --- สุ่มเหตุการณ์ ---
            int event = rand() % 100 + 1;

            if (event <= 40) { 
                int monster_hp, monster_atk;
                if (diff == 1) { monster_hp = rand() % 21 + 20; monster_atk = rand() % 6 + 5; }
                else if (diff == 2) { monster_hp = rand() % 51 + 50; monster_atk = rand() % 16 + 10; }
                else if (diff == 3) { monster_hp = rand() % 51 + 100; monster_atk = rand() % 16 + 20; }
                else { monster_hp = rand() % 51 + 150; monster_atk = rand() % 21 + 30; }

                clearScreen();
                if (isThai) cout << "⚠️ คุณเจอสัตว์ประหลาด! (เลือด: " << monster_hp << ")\n";
                else cout << "⚠️ Monster! (HP: " << monster_hp << ")\n";
                
                while (monster_hp > 0 && hp > 0) {
                    if (isThai) cout << "❤️ เลือด: " << hp << " | กด K(โจมตี) J(หนี 50%) L(กินยา): ";
                    else cout << "❤️ HP: " << hp << " | Press K(Attack) J(Flee 50%) L(Heal): ";
                    
                    char c_key = tolower(getch());
                    cout << "\n";

                    if (c_key == 'k') {
                        int dmg = rand() % 16 + 15;
                        monster_hp -= dmg;
                        if (isThai) cout << "⚔️ โจมตี " << dmg << " หน่วย!\n";
                        else cout << "⚔️ Dealt " << dmg << "!\n";
                    } else if (c_key == 'j') {
                        if (rand() % 100 < 50) {
                            if (isThai) cout << "🏃 หนีสำเร็จ!\n";
                            else cout << "🏃 Escaped!\n";
                            usleep(1000000);
                            break;
                        } else {
                            if (isThai) cout << "❌ หนีไม่สำเร็จ!\n";
                            else cout << "❌ Failed to escape!\n";
                        }
                    } else if (c_key == 'l') {
                        if (potions > 0) {
                            hp = min(200, hp + 50);
                            potions--;
                            if (isThai) cout << "🧪 กินยา ฟื้นฟู 50 HP!\n";
                            else cout << "🧪 Healed 50 HP!\n";
                        } else {
                            if (isThai) cout << "❌ ยาหมดแล้ว!\n";
                            else cout << "❌ No potions left!\n";
                            continue;
                        }
                    } else continue;

                    if (monster_hp > 0) {
                        hp -= monster_atk;
                        if (isThai) cout << "💥 ศัตรูโจมตี " << monster_atk << "!\n";
                        else cout << "💥 Monster attacked " << monster_atk << "!\n";
                    }
                }

                if (hp <= 0) { gameOver = true; break; }

                if (monster_hp <= 0) {
                    int reward = rand() % 31 + 20;
                    gold += reward;
                    if (isThai) cout << "🎉 ชนะ! ได้ " << reward << " Gold\n(กดปุ่มใดก็ได้...)";
                    else cout << "🎉 Victory! Got " << reward << " Gold\n(Press any key...)";
                    getch();
                }
            }
            else if (event <= 60) { 
                if (rand() % 2 == 0) {
                    int g = rand() % 71 + 30;
                    gold += g;
                    if (isThai) cout << "🎁 เจอหีบสมบัติ! ได้ " << g << " Gold\n";
                    else cout << "🎁 Treasure! Got " << g << " Gold\n";
                } else {
                    int p = rand() % 5 + 2; // ให้ยา 2-6 ขวด
                    potions += p;
                    if (isThai) cout << "🎁 เจอหีบยา! ได้ " << p << " ขวด\n";
                    else cout << "🎁 Found " << p << " potions!\n";
                }
                usleep(1000000);
            }
            else if (event <= 80) { 
                int heal = rand() % 51 + 50; // ฮีล 50-100 HP
                hp = min(200, hp + heal);
                if (isThai) cout << "⛲ เจอบ่อน้ำพุ! ฟื้นฟู " << heal << " HP\n";
                else cout << "⛲ Fountain! Healed " << heal << " HP\n";
                usleep(1000000);
            }
            else if (event <= 95) { 
                int dmg = rand() % 21 + 10;
                hp -= dmg;
                if (isThai) cout << "🪤 เหยียบกับดัก! เสียเลือด " << dmg << " HP\n";
                else cout << "🪤 Trap! Took " << dmg << " damage\n";
                usleep(1000000);
            }
            else { 
                if (isThai) cout << "...คุณเดินสำรวจไปเรื่อยๆ\n";
                else cout << "...You walk silently.\n";
                usleep(500000);
            }
        }
    }

    if (gameOver) {
        clearScreen();
        if (isThai) cout << "💀 คุณตายในดันเจี้ยน... GAME OVER 💀\nคุณเดินได้ " << steps << " ชั้น และเก็บเงินได้ " << gold << " Gold\n";
        else cout << "💀 You died... GAME OVER 💀\nYou reached floor " << steps << " and got " << gold << " Gold.\n";
        usleep(3000000);
    }

    return 0;
}
