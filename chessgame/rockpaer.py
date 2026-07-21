import random

print("=" * 50)
print("       ROCK PAPER SCISSORS GAME")
print("=" * 50)

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0
draws = 0

while True:

    print("\nChoose one:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    user_choice = input("\nEnter your choice (rock/paper/scissors): ").lower()

    if user_choice not in choices:
        print("\n❌ Invalid choice! Please try again.")
        continue

    computer_choice = random.choice(choices)

    print("\n-----------------------------")
    print(f"You chose      : {user_choice.capitalize()}")
    print(f"Computer chose : {computer_choice.capitalize()}")
    print("-----------------------------")

    if user_choice == computer_choice:
        print("🤝 It's a Draw!")
        draws += 1

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("🎉 You Win!")
        user_score += 1

    else:
        print("💻 Computer Wins!")
        computer_score += 1

    print("\nCurrent Score")
    print("----------------")
    print(f"You       : {user_score}")
    print(f"Computer  : {computer_score}")
    print(f"Draws     : {draws}")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        break

print("\n" + "=" * 50)
print("             FINAL RESULT")
print("=" * 50)

print(f"Your Score      : {user_score}")
print(f"Computer Score  : {computer_score}")
print(f"Draws           : {draws}")

if user_score > computer_score:
    print("\n🏆 Congratulations! You are the Overall Winner!")
elif computer_score > user_score:
    print("\n💻 Computer is the Overall Winner!")
else:
    print("\n🤝 The Match Ends in a Draw!")

print("\nThanks for Playing!")