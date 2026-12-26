#include <iostream>
#include <cstdlib>
#include <ctime>
#include <string>
#include <cctype>
#include <vector>

using namespace std;

const int SIZE = 7; // ตาราง 7x7 (A-G, 1-7)

// โครงสร้างกองเรือ
struct Fleet {
    int shipBoard[SIZE][SIZE]; // 0 = น้ำ, >0 = รหัสเรือ
    int shotBoard[SIZE][SIZE]; // 0 = ยังไม่ยิง, 1 = ยิงพลาด, 2 = ยิงโดน
    int shipHits[5];           // จำนวนช่องที่โดนของเรือแต่ละลำ
    int shipSize[5];           // ขนาดเรือแต่ละลำ
    int totalShips;            // จำนวนเรือ
};

void clearScreen() {
    system("clear");
}

// สุ่มวางเรือลงตาราง
void placeFleet(Fleet &f) {
    int sizes[4] = {3, 2, 2, 1}; // เรือประจัญบาน, ลาดตระเวน, พิฆาต, ลาดตระเวนเล็ก
    f.totalShips = 4;

    for (int i = 0; i < SIZE; i++) {
        for (int j = 0; j < SIZE; j++) {
            f.shipBoard[i][j] = 0;
            f.shotBoard[i][j] = 0;
        }
    }
    for (int i = 0; i < 5; i++) {
        f.shipHits[i] = 0;
        f.shipSize[i] = 0;
    }

    for (int s = 0; s < f.totalShips; s++) {
        int id = s + 1;
        int len = sizes[s];
        f.shipSize[id] = len;

        bool placed = false;
        while (!placed) {
            int dir = rand() % 2; // 0 = นอน, 1 = ตั้ง
            int r = rand() % SIZE;
            int c = rand() % SIZE;
            bool ok = true;

            if (dir == 0) { // นอน (แนวนอน)
                if (c + len > SIZE) ok = false;
                else {
                    for (int k = 0; k < len; k++)
                        if (f.shipBoard[r][c + k] != 0) ok = false;
                }
            } else { // ตั้ง (แนวตั้ง)
                if (r + len > SIZE) ok = false;
                else {
                    for (int k = 0; k < len; k++)
                        if (f.shipBoard[r + k][c] != 0) ok = false;
                }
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

// วาดตาราง (ซ่อน=true สำหรับตารางศัตรู)
void drawBoard(Fleet &f, bool hideShips, bool isThai) {
    cout << "   A B C D E F G\n";
    for (int r = 0; r < SIZE; r++) {
        cout << " " << (r + 1) << " ";
        for (int c = 0; c < SIZE; c++) {
            if (f.shotBoard[r][c] == 1) {
                cout << "O "; // ยิงพลาด
            } else if (f.shotBoard[r][c] == 2) {
                cout << "X "; // ยิงโดน
            } else {
                if (!hideShips && f.shipBoard[r][c] > 0) {
                    cout << "# "; // มีเรือ
                } else {
                    cout << "~ "; // น้ำ
                }
            }
        }
        cout << "\n";
    }
}

// ตรวจสอบว่ายิงโดนเรือไหม
int fireAt(Fleet &f, int r, int c) {
    // คืนค่า: 0 = พลาด, 1 = โดน, 2 = จมเรือ
    if (f.shotBoard[r][c] != 0) return -1; // ยิงซ้ำ

    if (f.shipBoard[r][c] > 0) {
        int id = f.shipBoard[r][c];
        f.shotBoard[r][c] = 2;
        f.shipHits[id]++;
        if (f.shipHits[id] >= f.shipSize[id]) return 2; // จมเรือ
        return 1; // โดน
    } else {
        f.shotBoard[r][c] = 1;
        return 0; // พลาด
    }
}

// เช็กว่าจมเรือครบหมดหรือยัง
bool isFleetDestroyed(Fleet &f) {
    for (int s = 1; s <= f.totalShips; s++) {
        if (f.shipHits[s] < f.shipSize[s]) return false;
    }
    return true;
}

// คอมพิวเตอร์เลือกจุดยิง (สุ่มไม่ซ้ำ)
void aiChooseShot(Fleet &playerFleet, int &outR, int &outC) {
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
    placeFleet(player);
    placeFleet(enemy);

    while (true) {
        clearScreen();
        cout << "========================================\n";
        if (isThai) cout << "   🚢 ศึกยุทธนาวี Battleship (7x7)\n";
        else        cout << "   🚢 Naval Battleship (7x7)\n";
        cout << "========================================\n";

        if (isThai) cout << " [ทะเลศัตรู - ซ่อนเรือ]\n";
        else        cout << " [Enemy Waters - Hidden]\n";
        drawBoard(enemy, true, isThai);

        cout << "\n";
        if (isThai) cout << " [ทะเลฝ่ายเรา - เรือของเรา]\n";
        else        cout << " [Your Waters - Your Fleet]\n";
        drawBoard(player, false, isThai);

        cout << "\n";
        if (isThai) cout << "สัญลักษณ์: ~ น้ำ | # เรือเรา | O ยิงพลาด | X ยิงโดน\n";
        else        cout << "Symbols: ~ water | # ship | O miss | X hit\n";

        cout << (isThai ? "เลือกพิกัดยิงศัตรู (เช่น A1-G7 หรือ q ออก): " : "Enter target (e.g. A1-G7 or q to quit): ");
        string input;
        cin >> input;

        if (input == "q" || input == "Q") {
            cout << (isThai ? "ออกจากการรบแล้ว\n" : "Exiting battle\n");
            break;
        }

        if (input.length() != 2) {
            cout << (isThai ? "รูปแบบไม่ถูกต้อง กด Enter..." : "Invalid format. Press Enter...");
            cin.ignore(); cin.get();
            continue;
        }

        int c = toupper(input[0]) - 'A';
        int r = input[1] - '1';

        if (c < 0 || c >= SIZE || r < 0 || r >= SIZE) {
            cout << (isThai ? "พิกัดนอกตาราง กด Enter..." : "Out of bounds. Press Enter...");
            cin.ignore(); cin.get();
            continue;
        }

        int res = fireAt(enemy, r, c);
        if (res == -1) {
            cout << (isThai ? "คุณเคยยิงพิกัดนี้ไปแล้ว! กด Enter..." : "Already targeted! Press Enter...");
            cin.ignore(); cin.get();
            continue;
        }

        if (res == 2) {
            cout << (isThai ? "💥 ยิงโดน! และจมเรือศัตรูสำเร็จ! กด Enter..." : "💥 HIT! Enemy ship sunk! Press Enter...");
        } else if (res == 1) {
            cout << (isThai ? "💥 ยิงโดน! กด Enter..." : "💥 HIT! Press Enter...");
        } else {
            cout << (isThai ? "💦 ยิงพลาด! กด Enter..." : "💦 MISS! Press Enter...");
        }
        cin.ignore(); cin.get();

        if (isFleetDestroyed(enemy)) {
            clearScreen();
            cout << "========================================\n";
            cout << (isThai ? "🎉 ชัยชนะ! คุณจมกองเรือศัตรูได้ทั้งหมด!\n" : "🎉 VICTORY! You destroyed the enemy fleet!\n");
            cout << "========================================\n";
            break;
        }

        // ตาคอมพิวเตอร์ยิงสวนกลับ
        int aiR, aiC;
        aiChooseShot(player, aiR, aiC);
        int aiRes = fireAt(player, aiR, aiC);

        cout << "\n";
        char colChar = 'A' + aiC;
        cout << (isThai ? "ศัตรูยิงกลับที่พิกัด: " : "Enemy fires at: ") << colChar << (aiR + 1) << " -> ";
        if (aiRes == 2) {
            cout << (isThai ? "💥 เรือเราถูกจม!\n" : "💥 Your ship was sunk!\n");
        } else if (aiRes == 1) {
            cout << (isThai ? "💥 เรือเราโดนยิง!\n" : "💥 Your ship was hit!\n");
        } else {
            cout << (isThai ? "💦 ศัตรูยิงพลาด!\n" : "💦 Enemy missed!\n");
        }
        cout << (isThai ? "(กด Enter เพื่อเล่นต่อ...)" : "(Press Enter to continue...)");
        cin.ignore(); cin.get();

        if (isFleetDestroyed(player)) {
            clearScreen();
            cout << "========================================\n";
            cout << (isThai ? "💀 พ่ายแพ้! กองเรือของคุณถูกจมหมดแล้ว\n" : "💀 DEFEAT! Your fleet has been destroyed\n");
            cout << "========================================\n";
            break;
        }
    }

    return 0;
}
