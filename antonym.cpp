#include <iostream>
#include <string>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <cctype>
#include <algorithm>

using namespace std;

struct WordPair {
    string word;
    string antonym;
};

string trim(const string &s) {
    size_t start = 0;
    while (start < s.length() && isspace((unsigned char)s[start])) start++;
    size_t end = s.length();
    while (end > start && isspace((unsigned char)s[end - 1])) end--;
    return s.substr(start, end - start);
}

// แปลงคำตอบเป็นคีย์สำหรับเทียบ: ลบช่องว่าง, lower ASCII, sort byte
string normKey(const string &s) {
    string out;
    for (size_t i = 0; i < s.size(); i++) {
        unsigned char ch = (unsigned char)s[i];
        if (isspace(ch)) continue;
        if (ch >= 'A' && ch <= 'Z') ch = ch - 'A' + 'a';
        out += (char)ch;
    }
    sort(out.begin(), out.end());
    return out;
}

int main() {
    int lang = 0;
    system("clear");
    cout << "========================================\n";
    cout << "  Select Language / เลือกภาษา\n";
    cout << "========================================\n";
    cout << "1. ภาษาไทย\n2. English\n";
    while (lang != 1 && lang != 2) {
        cout << "Choose / เลือก (1/2): ";
        cin >> lang;
        cin.ignore();
    }
    bool isThai = (lang == 1);

    vector<WordPair> words;
    if (isThai) {
        words.push_back({"ได้", "ไม่ได้"});
        words.push_back({"ใหญ่", "เล็ก"});
        words.push_back({"สูง", "ต่ำ"});
        words.push_back({"ร้อน", "เย็น"});
        words.push_back({"เร็ว", "ช้า"});
        words.push_back({"กลางวัน", "กลางคืน"});
        words.push_back({"เปิด", "ปิด"});
        words.push_back({"หนัก", "เบา"});
        words.push_back({"สะอาด", "สกปรก"});
        words.push_back({"ใกล้", "ไกล"});
        words.push_back({"แข็ง", "อ่อน"});
        words.push_back({"รวย", "จน"});
        words.push_back({"มาก", "น้อย"});
        words.push_back({"ก่อน", "หลัง"});
        words.push_back({"เข้า", "ออก"});
    } else {
        words.push_back({"can", "cannot"});
        words.push_back({"big", "small"});
        words.push_back({"tall", "short"});
        words.push_back({"hot", "cold"});
        words.push_back({"fast", "slow"});
        words.push_back({"day", "night"});
        words.push_back({"open", "close"});
        words.push_back({"heavy", "light"});
        words.push_back({"clean", "dirty"});
        words.push_back({"near", "far"});
        words.push_back({"hard", "soft"});
        words.push_back({"rich", "poor"});
        words.push_back({"many", "few"});
        words.push_back({"before", "after"});
        words.push_back({"enter", "exit"});
    }

    srand((unsigned int)time(NULL));
    int score = 0;
    int lives = 3;
    int lastIdx = -1;

    while (lives > 0) {
        int idx = rand() % words.size();
        while ((int)words.size() > 1 && idx == lastIdx) {
            idx = rand() % words.size();
        }
        lastIdx = idx;

        system("clear");
        cout << "========================================\n";
        if (isThai) cout << "  🎯 เกมทายคำตรงข้าม\n";
        else        cout << "  🎯 Antonym Quiz Game\n";
        cout << "========================================\n";
        cout << (isThai ? "คะแนน: " : "Score: ") << score
             << (isThai ? " | ชีวิต: " : " | Lives: ") << lives << "\n";
        cout << "----------------------------------------\n";
        cout << (isThai ? "คำว่า: " : "Word: ") << words[idx].word << "\n";
        cout << (isThai ? "คำตรงข้ามคืออะไร? (พิมพ์ q เพื่อออก): " : "What is the antonym? (type q to quit): ");

        string ans;
        getline(cin, ans);
        ans = trim(ans);

        if (ans == "q" || ans == "Q") {
            cout << (isThai ? "ออกจากเกมแล้ว\n" : "Quit game\n");
            break;
        }

        string expected = words[idx].antonym;
        if (normKey(ans) == normKey(expected)) {
            score += 10;
            cout << (isThai ? "✅ ถูกต้อง! +10 คะแนน\n" : "✅ Correct! +10 points\n");
        } else {
            lives--;
            cout << (isThai ? "❌ ผิด! คำตอบที่ถูกคือ: " : "❌ Wrong! Correct answer: ") << words[idx].antonym << "\n";
            if (lives > 0) {
                cout << (isThai ? "เหลือชีวิต: " : "Lives left: ") << lives << "\n";
            }
        }
        cout << (isThai ? "(กด Enter เพื่อไปต่อ...)" : "(Press Enter to continue...)");
        string dummy;
        getline(cin, dummy);
    }

    system("clear");
    cout << "========================================\n";
    if (lives <= 0) {
        cout << (isThai ? "💀 เกมจบ! ชีวิตหมดแล้ว\n" : "💀 Game Over! Out of lives\n");
    }
    cout << (isThai ? "คะแนนรวม: " : "Total Score: ") << score << "\n";
    cout << "========================================\n";
    return 0;
}
