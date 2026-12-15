import random
import os
import time

def clear():
    os.system('clear')

# คลังคำศัพท์
words = ["PYTHON", "ANDROID", "TERMUX", "KORNENGEL", "ROBLOX", "MINECRAFT", "HARDWARE", "SOFTWARE", "SCHOOL", "QUIT"]

def main():
    word = random.choice(words)
    guessed = []
    tries = 6

    while tries > 0:
        clear()
        print("=========================")
        print("      🧩 HANGMAN 🧩      ")
        print("=========================")
        
        display = ""
        for char in word:
            if char in guessed:
                display += char + " "
            else:
                display += "_ "
                
        print(f"\nWord: {display}")
        print(f"Tries left: {tries} ❤️")
        print(f"Guessed: {', '.join(guessed)}")
        
        if "_" not in display:
            print("\n🎉 YOU WIN! You saved the man! 🎉")
            break
            
        # เพิ่มข้อความแนะนำให้พิมพ์ /quit
        guess = input("\nGuess a letter (or type '/quit' to exit): ").upper()
        
        # ตรวจสอบว่าพิมพ์ /quit หรือไม่
        if guess == '/QUIT':
            print("\nExiting game. Bye! 👋")
            time.sleep(1)
            break
            
        if len(guess) == 1 and guess.isalpha():
            if guess in guessed:
                print("You already guessed that!")
                time.sleep(1)
            else:
                guessed.append(guess)
                if guess not in word:
                    tries -= 1
        else:
            print("Please enter a single letter.")
            time.sleep(1)

    if tries == 0:
        print(f"\n💀 GAME OVER! The word was: {word}")

    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()
