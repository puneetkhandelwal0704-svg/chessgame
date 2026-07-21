import random

print("=" * 50)
print("         COIN TOSS GAME")
print("=" * 50)

user_score = 0
computer_score = 0

while True:
    print("\nChoose:")
    print("1. Heads")
    print("2. Tails")

    user_choice = input("\nEnter your choice (heads/tails): ").lower()

    if user_choice not in ["heads", "tails"]:
        print("❌ Invalid choice! Please enter Heads or Tails.")
        continue

    toss_result = random.choice(["heads", "tails"])

    print("\n🎲 Tossing the coin...")

    print(f"\nYou chose      : {user_choice.capitalize()}")
    print(f"Coin landed on : {toss_result.capitalize()}")

    if user_choice == toss_result:
        print("\n🎉 Congratulations! You guessed correctly.")
        user_score += 1
    else:
        print("\n😔 Wrong guess! Better luck next time.")
        computer_score += 1

    print("\nCurrent Score")
    print("-" * 20)
    print(f"You        : {user_score}")
    print(f"Computer   : {computer_score}")

    play_again = input("\nDo you want to toss again? (yes/no): ").lower()

    if play_again != "yes":
        break

print("\n" + "=" * 50)
print("           FINAL RESULT")
print("=" * 50)

print(f"Your Score      : {user_score}")
print(f"Computer Score  : {computer_score}")

if user_score > computer_score:
    print("\n🏆 You are the Overall Winner!")
elif computer_score > user_score:
    print("\n💻 Computer Wins Overall!")
else:
    print("\n🤝 Match Draw!")

print("\nThanks for playing!")