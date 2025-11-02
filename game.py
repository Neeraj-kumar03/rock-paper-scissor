import random

print("\n---Rock Paper Scissor Game---")

def funGame():
    choice=["rock", "paper", "scissor"]
    user=input("Enter your choice:").lower()

    if user not in choice:
        print("Invalid Choice!, Please Retry.")
        return

    computer=random.choice(choice)
    print(f"Computer choice: ", computer)

    if user==computer:
        print("It is Tie!")
    elif (user=="rock" and computer=="scissor") or (user=="paper" and computer=="rock") or (user=="scissor" and computer=="paper"):
        print("You Won!")
    else:
        print("Computer Won!")


def main():
    while True:
        funGame()
        action=input("Do you wnat play again (yes/no):").lower()
        if action == "no":
            print("Thanks for coming!")
            break

main()                        