import random

words = ["python", "computer", "developer", "program", "keyboard"]

word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = []

print("===== HANGMAN GAME =====")

while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Used Letters:", ", ".join(used_letters))
    print("Attempts Left:", attempts)

    letter = input("Enter a letter: ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("Enter only one alphabet.")
        continue

    if letter in used_letters:
        print("Already guessed!")
        continue

    used_letters.append(letter)

    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
        print("Correct!")
    else:
        attempts -= 1
        print("Wrong!")

if "_" not in guessed:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)