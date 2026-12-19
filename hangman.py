import random


words = ["SPARKLE", "LIGHT", "PYTHON", "COMPUTER", "CODING", "LOVELY"]

chosen_word = random.choice(list(words))

def display_guess(word, guessed_letters):
    ans = ""
    for letter in word:
        if letter in guessed_letters:
            ans += letter + " "
        else:
            ans += "_ "
    return ans

word = set(chosen_word)

lives = 6
guessed_letters = set()
wrong_guesses = set()

print("Welcome to the HangMan Game!🥳")
print("Guess the secret word🤫 ")

while lives > 0:

    print("\nWord:", display_guess(chosen_word, guessed_letters))
    print("Lives left:", lives)

    letter = input("Enter a letter: ").upper()

    if len(letter) != 1 or not letter.isalpha():
        print("Please enter a single alphabet!")
        continue

    if letter in guessed_letters or letter in wrong_guesses:
        print("You already guessed this letter!")
        continue

    if letter in chosen_word:
        guessed_letters.add(letter)
        word.remove(letter)

        print("Good guess! Keep going!")

        if len(word) == 0:
            print("\nHurrah!! You guessed the word!")
            print("The word is:", chosen_word)
            break

    else:
        wrong_guesses.add(letter)
        lives -= 1
        print("Oh-oh! You lost one life!")

else:
    print("\nOops! You lost!")
    print("The word was:", chosen_word)
