import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

while True:
    user = input("Enter rock/paper/scissors: ").lower()
    computer = random.choice(choices)

    print("Computer:", computer)

    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")
        user_score += 1
    else:
        print("Computer wins!")
        computer_score += 1

    print(f"Score -> You: {user_score}, Computer: {computer_score}")

    again = input("Play again? (y/n): ")
    if again.lower() != 'y':
        break
