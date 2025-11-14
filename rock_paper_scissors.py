import random
while True:
    user_action = input("let's play a game! (Rock, Paper, Scissors!)pick your choice")
    possible_actions = ["Rock", "Paper", "Scissors"]
    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action} Computer chose {computer_action}.\n")


    if user_action == computer_action:
        print("Both chose {user_action}. it's a tie!")
    elif user_action == "Rock":
        if computer_action == "Scissors":
            print("Rock Smashes Scissors! You win!!")
    elif user_action == "Scissors":
        if computer_action == "Paper":
            print("Scissors Cuts Paper! You WIN!")
    elif user_action == "Paper":
        if computer_action == "Rock":
            print("Paper covers scissors. You win!")
    elif user_action == "Rock":
        if computer_action == "Paper":
            print("Paper covers rock! Unfortunately, the computer won!!")  
    elif user_action == "Paper":
        if computer_action == "Scissors":
            print("Scissors Cuts through Paper! computer wins this round!!")
    elif user_action == "Scissors":
        if computer_action == "Rock":
            print("Rock Smashes Scissors! the Bot won!!")
    print("Play again? (yes / no)")
    play_again = input("Play again type yes to play and no to not")
    if play_again != "yes":
        break