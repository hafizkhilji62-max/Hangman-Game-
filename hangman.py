import random

# Words + hints
words_data = {
    "apple": "A fruit",
    "tiger": "A wild animal",
    "chair": "Used to sit",
    "house": "Place to live",
    "pizza": "Popular fast food"
}

score = 0

print("🎮 Welcome to Advanced Hangman Game!")

while True:
    word, hint = random.choice(list(words_data.items()))
    guessed_letters = []
    lives = 6
    hint_used = False

    print("\n🔥 New Game Started!")

    while lives > 0:
        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("❤️ Lives:", "♥" * lives)
        print("🏆 Score:", score)

        # Win condition
        if all(letter in guessed_letters for letter in word):
            print("🎉 You WON! The word was:", word)
            score += 10
            break

        print("\nOptions:")
        print("1. Guess a letter")
        print("2. Use Hint (-2 lives)")

        choice = input("Choose option (1/2): ")

        if choice == "2":
            if not hint_used:
                print("💡 Hint:", hint)
                lives -= 2
                hint_used = True
            else:
                print("⚠️ Hint already used!")
            continue

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1:
            print("⚠️ Enter only one letter!")
            continue

        if guess in guessed_letters:
            print("⚠️ Already guessed!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct!")
        else:
            lives -= 1
            print("❌ Wrong!")

    if lives == 0:
        print("💀 You LOST! The word was:", word)

    print("\n📊 Current Score:", score)

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("👋 Final Score:", score)
        print("Thanks for playing!")
        break