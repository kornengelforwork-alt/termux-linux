#include <iostream>
#include <cstdlib>
#include <ctime>
#include <string>
#include <cctype>
#include <vector>
#include <utility>

using namespace std;

const int SIZE = 7;

struct Fleet {
    int shipBoard[SIZE][SIZE];
    int shotBoard[SIZE][SIZE];
    int shipHits[6];
    int shipSize[6];
    int totalShips;
};

void clearScreen() {
    system("clear");
}

void placeFleet(Fleet &f, int numShips) {
    int sizes[5] = {3, 2, 2, 1, 1};
    f.totalShips = numShips;

    for (int i = 0; i < SIZE; i++)
        for (int j = 0; j < SIZE; j++) {
            f.shipBoard[i][j] = 0;
            f.shotBoard[i][j] = 0;
        }
    for (int i = 0; i < 6; i++) {
        f.shipHits[i] = 0;
        f.shipSize[i] = 0;
    }

    for (int s = 0; s < f.totalShips; s++) {
        int id = s + 1;
        int len = sizes[s];
        f.shipSize[id] = len;

        bool placed = false;
        while (!placed) {
            int dir = rand() % 2;
            int r = rand() % SIZE;
            int c = rand() % SIZE;
            bool ok = true;

            if (dir == 0) {
                if (c + len > SIZE) ok = false;
                else
                    for (int k = 0; k < len; k++)
                        if (f.shipBoard[r][c + k] != 0) ok = false;
            } else {
                if (r + len > SIZE) ok = false;
                else
                    for (int k = 0; k < len; k++)
                        if (f.shipBoard[r + k][c] != 0) ok = false;
            }

            if (ok) {
                for (int k = 0; k < len; k++) {
                    if (dir == 0) f.shipBoard[r][c + k] = id;
                    else f.shipBoard[r + k][c] = id;
                }
                placed = true;
            }
        }
    }
}

// แสดงตาราง (เปิดเรือทั้งสองฝ่ายตามที่ขอ)
void drawBoard(Fleet &f) {
    cout << "   A B C D E F G\n";
    for (int r = 0; r < SIZE; r++) {
        cout << " " << (r + 1) << " ";
        for (int c = 0; c < SIZE; c++) {
            if (f.shotBoard[r][c] == 1) {
                cout << "O ";
            } else if (f.shotBoard[r][c] == 2) {
                cout << "X ";
            } else {
                if (f.shipBoard[r][c] > 0) cout << "# ";
                else cout << "~ ";
            }
        }
        cout << "\n";
    }
}

int fireAt(Fleet &f, int r, int c) {
    if (f.shotBoard[r][c] != 0) return -1;
    if (f.shipBoard[r][c] > 0) {
        int id = f.shipBoard[r][c];
        f.shotBoard[r][c] = 2;
        f.shipHits[id]++;
        if (f.shipHits[id] >= f.shipSize[id]) return 2;
        return 1;
    } else {
        f.shotBoard[r][c] = 1;
        return 0;
    }
}

bool isFleetDestroyed(Fleet &f) {
    for (int s = 1; s <= f.totalShips; s++)
        if (f.shipHits[s] < f.shipSize[s]) return false;
    return true;
}

void aiChooseShot(Fleet &playerFleet, int &outR, int &outC) {
    vector<pair<int, int> > candidates;
    for (int r = 0; r < SIZE; r++) {
        for (int c = 0; c < SIZE; c++) {
            if (playerFleet.shotBoard[r][c] == 2) {
                int dr[4] = {-1, 1, 0, 0};
                int dc[4] = {0, 0, -1, 1};
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d];
                    int nc = c + dc[d];
                    if (nr >= 0 && nr < SIZE && nc >= 0 && nc < SIZE &&
                        playerFleet.shotBoard[nr][nc] == 0) {
                        candidates.push_back(make_pair(nr, nc));
                    }
                }
            }
        }
    }

    if (!candidates.empty() && (rand() % 100) < 70) {
        int idx = rand() % candidates.size();
        outR = candidates[idx].first;
        outC = candidates[idx].second;
        return;
    }

    while (true) {
        int r = rand() % SIZE;
        int c = rand() % SIZE;
        if (playerFleet.shotBoard[r][c] == 0) {
            outR = r;
            outC = c;
            return;
        }
    }
}

void repairShip(Fleet &f) {
    for (int r = 0; r < SIZE; r++) {
        for (int c = 0; c < SIZE; c++) {
            if (f.shotBoard[r][c] == 2) {
                int id = f.shipBoard[r][c];
                if (f.shipHits[id] > 0) {
                    f.shipHits[id]--;
                    f.shotBoard[r][c] = 0;
                    return;
                }
            }
        }
    }
}

bool parseCoord(string input, int &r, int &c) {
    if (input.length() != 2) return false;
    c = toupper(input[0]) - 'A';
    r = input[1] - '1';
    return (c >= 0 && c < SIZE && r >= 0 && r < SIZE);
}

int main() {
    srand((unsigned int)time(NULL));

    int lang = 0;
    clearScreen();
    cout << "========================================\n";
    cout << "  Select Language / เลือกภาษา\n";
    cout << "========================================\n";
    cout << "1. ภาษาไทย\n";
    cout << "2. English\n";
    while (lang != 1 && lang != 2) {
        cout << "Choose / เลือก (1/2): ";
        cin >> lang;
        while (getchar() != '\n');
    }
    bool isThai = (lang == 1);

    Fleet player, enemy;
    placeFleet(player, 5);
    placeFleet(enemy, 5);

    int skillPoints = 3;
    bool playerShield = false;
    int shots = 0;

    while (true) {
        clearScreen();
        cout << "========================================\n";
        if (isThai) cout << "   🚢 ศึกยุทธนาวี Battleship + Skills\n";
        else        cout << "   🚢 Naval Battleship + Skills\n";
        cout << "========================================\n";
        cout << (isThai ? "สกิลพอยต์ (SP): " : "Skill Points (SP): ") << skillPoints
             << (playerShield ? (isThai ? " | โล่: เปิดใช้งาน" : " | Shield: ACTIVE") : "") << "\n";

        if (isThai) cout << "\n [ทะเลศัตรู - เห็นเรือ]\n";
        else        cout << "\n [Enemy Waters - Visible]\n";
        drawBoard(enemy);

        cout << "\n";
        if (isThai) cout << " [ทะเลฝ่ายเรา]\n";
        else        cout << " [Your Waters]\n";
        drawBoard(player);

        cout << "\n";
        if (isThai) {
            cout << "สัญลักษณ์: ~ น้ำ | # เรือ | O ยิงพลาด | X ยิงโดน\n";
            cout << "พิมพ์พิกัด (A1-G7), 's' เพื่อใช้สกิล, หรือ 'q' ออก: ";
        } else {
            cout << "Symbols: ~ water | # ship | O miss | X hit\n";
            cout << "Enter target (A1-G7), 's' for skills, or 'q' to quit: ";
        }

        string input;
        cin >> input;

        if (input == "q" || input == "Q") {
            cout << (isThai ? "ออกจากการรบแล้ว\n" : "Exiting battle\n");
            break;
        }

        // เมนูสกิล
        if (input == "s" || input == "S") {
            while (true) {
                clearScreen();
                cout << "========================================\n";
                cout << (isThai ? "   ⚡ เมนูสกิล (SP: " : "   ⚡ Skill Menu (SP: ") << skillPoints << ")\n";
                cout << "========================================\n";
                if (isThai) {
                    cout << "1. ระดมยิงแถว/คอลัมน์ (Barrage) - 2 SP\n";
                    cout << "2. ยิงสองครั้ง (Double Shot) - 1 SP\n";
                    cout << "3. โล่พลังงาน (Shield) - 1 SP\n";
                    cout << "4. ซ่อมแซมเรือ (Repair) - 2 SP\n";
                    cout << "0. กลับไปยิงปกติ\n";
                } else {
                    cout << "1. Barrage (Row/Col Attack) - 2 SP\n";
                    cout << "2. Double Shot - 1 SP\n";
                    cout << "3. Shield (Block next hit) - 1 SP\n";
                    cout << "4. Repair Ship (+1 HP) - 2 SP\n";
                    cout << "0. Back to normal attack\n";
                }
                cout << (isThai ? "เลือกสกิล (0-4): " : "Choose skill (0-4): ");
                string sk;
                cin >> sk;

                if (sk == "0") break;

                if (sk == "1") {
                    if (skillPoints < 2) {
                        cout << (isThai ? "SP ไม่พอ! กด Enter..." : "Not enough SP! Press Enter...");
                        cin.ignore(); cin.get();
                        continue;
                    }
                    skillPoints -= 2;
                    cout << (isThai ? "เลือกแถว (1-7) หรือคอลัมน์ (A-G): " : "Choose row (1-7) or col (A-G): ");
                    string rc;
                    cin >> rc;
                    if (rc.length() != 1) continue;
                    char ch = toupper(rc[0]);
                    if (ch >= '1' && ch <= '7') {
                        int row = ch - '1';
                        for (int c = 0; c < SIZE; c++) {
                            int res = fireAt(enemy, row, c);
                            if (res == 2) skillPoints++;
                        }
                    } else if (ch >= 'A' && ch <= 'G') {
                        int col = ch - 'A';
                        for (int r = 0; r < SIZE; r++) {
                            int res = fireAt(enemy, r, col);
                            if (res == 2) skillPoints++;
                        }
                    }
                    cout << (isThai ? "💥 ระดมยิงเสร็จสิ้น! กด Enter..." : "💥 Barrage complete! Press Enter...");
                    cin.ignore(); cin.get();
                    break; // ใช้เทิร์นไปแล้ว
                } else if (sk == "2") {
                    if (skillPoints < 1) {
                        cout << (isThai ? "SP ไม่พอ! กด Enter..." : "Not enough SP! Press Enter...");
                        cin.ignore(); cin.get();
                        continue;
                    }
                    skillPoints--;
                    for (int i = 0; i < 2; i++) {
                        cout << (isThai ? "ยิงนัดที่ " : "Shot #") << (i + 1) << (isThai ? " (A1-G7): " : " (A1-G7): ");
                        string t; cin >> t;
                        int r, c;
                        if (parseCoord(t, r, c)) {
                            int res = fireAt(enemy, r, c);
                            if (res == 2) skillPoints++;
                            if (res == -1) cout << (isThai ? "ยิงซ้ำ!\n" : "Already shot!\n");
                            else if (res == 2) cout << (isThai ? "💥 จมเรือ!\n" : "💥 Sunk!\n");
                            else if (res == 1) cout << (isThai ? "💥 โดน!\n" : "💥 Hit!\n");
                            else cout << (isThai ? "💦 พลาด!\n" : "💦 Miss!\n");
                        }
                    }
                    cin.ignore(); cin.get();
                    break;
                } else if (sk == "3") {
                    if (skillPoints < 1) {
                        cout << (isThai ? "SP ไม่พอ! กด Enter..." : "Not enough SP! Press Enter...");
                        cin.ignore(); cin.get();
                        continue;
                    }
                    skillPoints--;
                    playerShield = true;
                    cout << (isThai ? "🛡️ เปิดโล่พลังงาน! กด Enter..." : "🛡️ Shield activated! Press Enter...");
                    cin.ignore(); cin.get();
                    // ใช้เทิร์นไปแล้ว
                    break;
                } else if (sk == "4") {
                    if (skillPoints < 2) {
                        cout << (isThai ? "SP ไม่พอ! กด Enter..." : "Not enough SP! Press Enter...");
                        cin.ignore(); cin.get();
                        continue;
                    }
                    skillPoints -= 2;
                    repairShip(player);
                    cout << (isThai ? "🔧 ซ่อมแซมเรือ 1 ช่อง! กด Enter..." : "🔧 Repaired 1 ship hit! Press Enter...");
                    cin.ignore(); cin.get();
                    break;
                }
            }
            if (isFleetDestroyed(enemy)) {
                clearScreen();
                cout << (isThai ? "🎉 ชัยชนะ! คุณจมกองเรือศัตรูได้ทั้งหมด!\n" : "🎉 VICTORY!\n");
                break;
            }
            // หลังใช้สกิล ศัตรูได้ยิงสวนกลับ
            int aiR, aiC;
            aiChooseShot(player, aiR, aiC);
            if (playerShield) {
                playerShield = false;
                cout << (isThai ? "\n🛡️ โล่ป้องกันการโจมตีของศัตรูไว้ได้!\n" : "\n🛡️ Shield blocked enemy attack!\n");
            } else {
                int aiRes = fireAt(player, aiR, aiC);
                cout << (isThai ? "\nศัตรูยิงกลับ: " : "\nEnemy fires: ") << char('A' + aiC) << (aiR + 1) << " -> ";
                if (aiRes == 2) cout << (isThai ? "💥 เรือเราจม!\n" : "💥 Ship sunk!\n");
                else if (aiRes == 1) cout << (isThai ? "💥 โดน!\n" : "💥 Hit!\n");
                else cout << (isThai ? "💦 พลาด!\n" : "💦 Miss!\n");
            }
            cout << (isThai ? "(กด Enter เพื่อเล่นต่อ...)" : "(Press Enter to continue...)");
            cin.ignore(); cin.get();
            if (isFleetDestroyed(player)) {
                cout << (isThai ? "💀 พ่ายแพ้!\n" : "💀 DEFEAT!\n");
                break;
            }
            continue;
        }

        // ยิงปกติ
        int r, c;
        if (!parseCoord(input, r, c)) {
            cout << (isThai ? "รูปแบบไม่ถูกต้อง กด Enter..." : "Invalid format. Press Enter...");
            cin.ignore(); cin.get();
            continue;
        }

        shots++;
        int res = fireAt(enemy, r, c);
        if (res == -1) {
            cout << (isThai ? "ยิงพิกัดนี้ไปแล้ว! กด Enter..." : "Already shot! Press Enter...");
            cin.ignore(); cin.get();
            continue;
        }
        if (res == 2) {
            skillPoints++;
            cout << (isThai ? "💥 จมเรือศัตรู! ได้ +1 SP! กด Enter..." : "💥 Sunk enemy ship! +1 SP! Press Enter...");
        } else if (res == 1) {
            cout << (isThai ? "💥 โดน! กด Enter..." : "💥 Hit! Press Enter...");
        } else {
            cout << (isThai ? "💦 พลาด! กด Enter..." : "💦 Miss! Press Enter...");
        }
        cin.ignore(); cin.get();

        if (isFleetDestroyed(enemy)) {
            clearScreen();
            cout << (isThai ? "🎉 ชัยชนะ! คุณจมกองเรือศัตรูได้ทั้งหมด!\n" : "🎉 VICTORY!\n");
            break;
        }

        // ตาศัตรู
        int aiR, aiC;
        aiChooseShot(player, aiR, aiC);
        if (playerShield) {
            playerShield = false;
            cout << (isThai ? "\n🛡️ โล่ป้องกันไว้ได้!\n" : "\n🛡️ Shield blocked!\n");
        } else {
            int aiRes = fireAt(player, aiR, aiC);
            cout << (isThai ? "\nศัตรูยิงกลับ: " : "\nEnemy fires: ") << char('A' + aiC) << (aiR + 1) << " -> ";
            if (aiRes == 2) cout << (isThai ? "💥 เรือเราจม!\n" : "💥 Ship sunk!\n");
            else if (aiRes == 1) cout << (isThai ? "💥 โดน!\n" : "💥 Hit!\n");
            else cout << (isThai ? "💦 พลาด!\n" : "💦 Miss!\n");
        }
        cout << (isThai ? "(กด Enter เพื่อเล่นต่อ...)" : "(Press Enter to continue...)");
        cin.ignore(); cin.get();

        if (isFleetDestroyed(player)) {
            clearScreen();
            cout << (isThai ? "💀 พ่ายแพ้! กองเรือคุณถูกจมหมดแล้ว\n" : "💀 DEFEAT!\n");
            break;
        }
    }

    return 0;
}
