import random

def game_result(player, computer):
    if player == computer:
        return "It's a tie!"

    
    if (player == "rock" and computer == "scissor") or \
       (player == "paper" and computer == "rock") or \
       (player == "scissor" and computer == "paper"):
        return "You win!"
    else:
        return "You lose!"

options = ["rock", "paper", "scissor"]

print("Welcome to !rock, "paper, scissor")
print("Choices:rock, "paper, scissor")

while True:
    player_choice = input("Enter your choice (or 'exit' to quit):\n   ").lower()
    if player_choice == "exit":
        print("Thanks for playing!")
        break
    if player_choice not in options:
        print("Invalid choice. Try again.")
        continue

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    result = game_result(player_choice, computer_choice)
    print(result)
    print("-" * 30)
