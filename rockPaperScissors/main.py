"""Ask the user to make a choice
 if the choice is not valis, error, else computer chooses
 print choices as emojis
 determine the winner
 Ask the user if they want to continue
 yes: continue, no: terminate"""

import random

emoji_dict = {
    'r': '🗿',
    'p': '📃',
    's': '✂'
}
valid_choice = ('r', 'p', 's')  # if we use tuple instead of list, it becomes impossible to change the list

print("Welcome to RPS!!")


def get_user_choice():
    while True:
        print("Rock Paper Scissor shoot:")
        user_choice = input('Rock/Paper/Scissor(r/p/s): ').lower()
        if user_choice in valid_choice:
            return user_choice
        else:
            print("invalid input")


def display_choices(user_choice, comp_choice):
    print(f"You chose:{emoji_dict[user_choice]}")
    print(f"the computer chose:{emoji_dict[comp_choice]}")


def determine_winner(user_choice, comp_choice):
    if user_choice == comp_choice:
        print("You have tied")

    elif (
            (user_choice == 'r' and comp_choice == 's') or
            (user_choice == 'p' and comp_choice == 'r') or
            (user_choice == 's' and comp_choice == 'p')):
        print("You won")

    else:
        print("Computer won")


def play_game():
    while True:
        user_choice = get_user_choice()

        comp_choice = random.choice(valid_choice)

        display_choices(user_choice, comp_choice)

        determine_winner(user_choice, comp_choice)

        cont = input("do u want to continue?(y/n)").lower()
        if cont == 'n':
            break


play_game()
print("Thank You!!")
