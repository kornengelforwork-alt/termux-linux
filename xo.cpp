#include <iostream>
#include <cstdlib>
#include <ctime>

using namespace std;

char board[3][3] = {{'1','2','3'}, {'4','5','6'}, {'7','8','9'}};
bool isThai = true;

void drawBoard() {
    system("clear");
    if (isThai) cout << "=== เกม XO (คุณคือ X, AI คือ O) ===\n\n";
    else cout << "=== XO Game (You are X, AI is O) ===\n\n";
    
    for (int i = 0; i < 3; i++) {
        cout << " " << board[i][0] << " | " << board[i][1] << " | " << board[i][2] << "\n";
        if (i < 2) cout << "---|---|---\n";
    }
    cout << "\n";
}

bool checkWin(char symbol) {
    for (int i = 0; i < 3; i++) {
        if (board[i][0] == symbol && board[i][1] == symbol && board[i][2] == symbol) return true;
        if (board[0][i] == symbol && board[1][i] == symbol && board[2][i] == symbol) return true;
    }
    if (board[0][0] == symbol && board[1][1] == symbol && board[2][2] == symbol) return true;
    if (board[0][2] == symbol && board[1][1] == symbol && board[2][0] == symbol) return true;
    return false;
}

bool isDraw() {
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            if (board[i][j] != 'X' && board[i][j] != 'O') return false;
    return true;
}

void playerMove() {
    int move;
    while (true) {
        if (isThai) cout << "ตาคุณ (X) เลือกช่อง (1-9): ";
        else cout << "Your turn (X), choose (1-9): ";
        cin >> move;
        
        if (move < 1 || move > 9) continue;
        
        int row = (move - 1) / 3;
        int col = (move - 1) % 3;
        
        if (board[row][col] != 'X' && board[row][col] != 'O') {
            board[row][col] = 'X';
            break;
        } else {
            if (isThai) cout << "❌ ช่องนี้ถูกเลือกไปแล้ว!\n";
            else cout << "❌ Square already taken!\n";
        }
    }
}

void aiMove() {
    if (isThai) cout << "AI กำลังคิด...\n";
    else cout << "AI is thinking...\n";
    
    while (true) {
        int move = rand() % 9 + 1;
        int row = (move - 1) / 3;
        int col = (move - 1) % 3;
        
        if (board[row][col] != 'X' && board[row][col] != 'O') {
            board[row][col] = 'O';
            if (isThai) cout << "AI เลือกช่อง " << move << "\n";
            else cout << "AI chose square " << move << "\n";
            break;
        }
    }
}

int main() {
    system("clear");
    cout << "--- Select Language / เลือกภาษา ---\n1. ภาษาไทย\n2. English\nChoose / เลือก: ";
    int lang;
    cin >> lang;
    isThai = (lang == 1);

    srand(time(0));
    
    while (true) {
        drawBoard();
        
        playerMove();
        if (checkWin('X')) {
            drawBoard();
            if (isThai) cout << "🎉🎉 ยินดีด้วย! คุณชนะ! 🎉🎉\n";
            else cout << "🎉🎉 Congratulations! You win! 🎉🎉\n";
            break;
        }
        if (isDraw()) {
            drawBoard();
            if (isThai) cout << "🤝 เสมอ! 🤝\n";
            else cout << "🤝 It's a Draw! 🤝\n";
            break;
        }

        aiMove();
        if (checkWin('O')) {
            drawBoard();
            if (isThai) cout << "💀 AI ชนะแล้ว! 💀\n";
            else cout << "💀 AI wins! 💀\n";
            break;
        }
        if (isDraw()) {
            drawBoard();
            if (isThai) cout << "🤝 เสมอ! 🤝\n";
            else cout << "🤝 It's a Draw! 🤝\n";
            break;
        }
    }

    return 0;
}
