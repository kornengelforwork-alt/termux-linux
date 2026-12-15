#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>
#include <time.h>

void clearScreen() {
    system("clear");
}

int main() {
    int lang = 0;
    clearScreen();
    printf("--- Select Language / เลือกภาษา ---\n");
    printf("1. ภาษาไทย\n2. English\n");
    while (lang != 1 && lang != 2) {
        printf("Choose / เลือก (1/2): ");
        scanf("%d", &lang);
        while (getchar() != '\n'); // clear buffer
    }

    const char *words_th[] = {"มังกร", "คอมพิวเตอร์", "ลินุกซ์", "สมอง", "เกม"};
    const char *words_en[] = {"DRAGON", "COMPUTER", "LINUX", "BRAIN", "GAME"};
    int wordCount = 5;

    srand((unsigned int)time(NULL));
    int idx = rand() % wordCount;

    char secret[50];
    if (lang == 1) strcpy(secret, words_th[idx]);
    else strcpy(secret, words_en[idx]);

    int len = strlen(secret);
    char guessed[50] = "";
    int lives = (lang == 1) ? 6 : 6;

    while (lives > 0) {
        clearScreen();
        printf("=====================================\n");
        if (lang == 1) {
            printf("=== เกมทายคำศัพท์ (Hangman) ===\n");
            printf("โอกาสที่เหลือ: %d\n", lives);
        } else {
            printf("=== Hangman Game ===\n");
            printf("Lives left: %d\n", lives);
        }
        printf("คำ: ");
        for (int i = 0; i < len; i++) {
            if (strchr(guessed, secret[i]) != NULL) printf("%c ", secret[i]);
            else printf("_ ");
        }
        printf("\n");

        int win = 1;
        for (int i = 0; i < len; i++) {
            if (strchr(guessed, secret[i]) == NULL) { win = 0; break; }
        }
        if (win) {
            printf(lang == 1 ? "\n🎉 คุณชนะ! คำตอบคือ: %s\n" : "\n🎉 You win! The word is: %s\n", secret);
            break;
        }

        printf(lang == 1 ? "ทายตัวอักษร: " : "Guess a letter: ");
        char ch;
        scanf(" %c", &ch);
        ch = toupper(ch);
        while (getchar() != '\n');

        if (strchr(guessed, ch) != NULL) {
            printf(lang == 1 ? "ทายตัวนี้ไปแล้ว!\n" : "Already guessed!\n");
            continue;
        }
        strncat(guessed, &ch, 1);

        if (strchr(secret, ch) == NULL) {
            lives--;
            if (lives == 0) {
                clearScreen();
                printf(lang == 1 ? "💀 คุณแพ้! คำตอบคือ: %s\n" : "💀 You lose! The word was: %s\n", secret);
            }
        }
    }
    return 0;
}