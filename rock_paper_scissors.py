import random

print("===== LET'S PLAY ROCK PAPER SCISSORS  =====")

choices = ["rock", "paper", "scissors"]

while True:

    player_choice = input("\nEnter Rock, Paper or Scissors: ").lower()

    if player_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    computer_choice = random.choice(choices)

    print("Computer chose:", computer_choice)

    if player_choice == computer_choice:
        print("Both selected the same option. It's a Tie.")

    elif player_choice == "rock" and computer_choice == "scissors":
        print("Congratulations! You won this round.")

    elif player_choice == "paper" and computer_choice == "rock":
        print("Congratulations! You won this round.")

    elif player_choice == "scissors" and computer_choice == "paper":
        print("Congratulations! You won this round.")

    else:
        print("Computer won this round.")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Game Over! Thanks for playing.")
        break