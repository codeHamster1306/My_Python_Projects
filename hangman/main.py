"""The computer chooses a word from the word list provided to it.
We get to see the number of dashes equal to the number of letters in the word
compare each input letter with the expected letter
if they match -> replace the dash with the letter
if not, hangman"""

import random
from words import words

# dictionary for hangman
hangman = {
    0: ("   ",
        "   ",
        "   "),
    1: (" O ",
        "   ",
        "   "),
    2: (" O ",
        " | ",
        "   "),
    3: (" O ",
        " | ",
        "/  "),
    4: (" O ",
        " | ",
        "/ \\"),
    5: (" O ",
        "/| ",
        "/ \\"),
    6: (" O ",
        "/|\\",
        "/ \\")
}


def display_man(wrong_guesses):
    print("---------------------")
    for line in hangman[wrong_guesses]:
        print(line)
    print("---------------------")


def display_hint(hint):
    print(" ".join(hint))


def display_answer(answer):
    print(" ".join(answer))


def main():
    # selecting the word
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    # print(hint)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        # display_answer(answer)
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("invalid input!!")
            continue

        if guess in guessed_letters:
            print("Alphabet already guessed!! Try another letter")
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess

        else:
            wrong_guesses += 1

        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("YOU WIN!!")
            is_running = False

        elif wrong_guesses >= 6:
            display_man(wrong_guesses)
            print("The correct answer is: ")
            display_answer(answer)
            print("YOU LOOSE!!")
            is_running = False


if __name__ == "__main__":
    main()