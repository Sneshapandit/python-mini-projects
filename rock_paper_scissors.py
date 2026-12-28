"""Play rock, paper, scissors against the computer."""
import random

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def get_user_choice():
    while True:
        choice = input("\nRock, paper, scissors or exit: ").strip().lower()
        if choice == "exit" or choice in BEATS:
            return choice
        print("Invalid choice.")


def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    return "user" if BEATS[user_choice] == computer_choice else "computer"


def main():
    messages = {"user": "You win!", "computer": "You lose!", "tie": "It's a tie!"}
    score = {"user": 0, "computer": 0, "tie": 0}

    print("Welcome to Rock, Paper, Scissors!")
    while (user_choice := get_user_choice()) != "exit":
        computer_choice = random.choice(list(BEATS))
        winner = determine_winner(user_choice, computer_choice)
        score[winner] += 1
        print(f"Computer chose {computer_choice}. {messages[winner]}")
        print(f"You {score['user']} | Computer {score['computer']} | Ties {score['tie']}")

    print("Thanks for playing!")


if __name__ == "__main__":
    main()
