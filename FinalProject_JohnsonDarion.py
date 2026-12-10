# CTI-110
# Final project- Rock, paper, scissors Demo Game
# Darion J
# 12/3/26
import random

outcomes = {
    "rock": {
        "rock":     "It's a tie!",
        "paper":    "You lose! Paper covers rock.",
        "scissors": "You win! Rock crushes scissors.",
    },
    "paper": {
        "rock":     "You win! Paper covers rock.",
        "paper":    "It's a tie!",
        "scissors": "You lose! Scissors cuts paper.",
    },
    "scissors": {
        "rock":     "You lose! Rock crushes scissors.",
        "paper":    "You win! Scissors cuts paper.",
        "scissors": "It's a tie!",
    },
}

def welcome_user():
    print("==============================")
    print(" Welcome to Rock, Paper, Scissors!")
    print("==============================")
    print("This game is going to be first to 3.")

def start_game():
    options = ("rock", "paper", "scissors")
    user_score = 0
    computer_score = 0

    while user_score < 3 and computer_score < 3:
        user = input("Enter your choice (rock, paper, scissors) or 'q' to quit: ").lower().strip()

        if user == "q":
            print("Thanks for playing!")
            return

        if user not in options:
            print("That isn't a valid answer. Please try again.")
            continue

        computer = random.choice(options)
        print(f"You chose {user}, computer chose {computer}.")

        message = outcomes[user][computer]
        print(message)

        if message.startswith("You win"):
            user_score += 1
        elif message.startswith("You lose"):
            computer_score += 1

        print(f"Score: You {user_score} - {computer_score} Computer\n")

    if user_score == 3:
        print("You won the match!")
    else:
        print("The computer won the match!")

welcome_user()
start_game()