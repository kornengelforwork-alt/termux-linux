#include <iostream>
#include <cstdlib>
#include <ctime>

using namespace std;

int main() {
    system("clear");
    int lang;
    cout << "--- Select Language / เลือกภาษา ---" << endl;
    cout << "1. ภาษาไทย" << endl;
    cout << "2. English" << endl;
    cout << "เลือก / Choose: ";
    cin >> lang;

    srand(time(0));
    int secret = rand() % 100 + 1;
    int guess = 0;

    system("clear");
    if (lang == 1) {
        cout << "=== เกมทายตัวเลข 1-100 ===" << endl;
        while (guess != secret) {
            cout << "ทายเลข: ";
            cin >> guess;
            if (guess > secret) cout << "สูงไป!" << endl;
            else if (guess < secret) cout << "ต่ำไป!" << endl;
            else cout << "🎉 ถูกต้อง! คำตอบคือ " << secret << endl;
        }
    } else {
        cout << "=== Number Guessing Game 1-100 ===" << endl;
        while (guess != secret) {
            cout << "Guess: ";
            cin >> guess;
            if (guess > secret) cout << "Too high!" << endl;
            else if (guess < secret) cout << "Too low!" << endl;
            else cout << "🎉 Correct! The number is " << secret << endl;
        }
    }
    return 0;
}
