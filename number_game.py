import random
playing = True
number = str(random.radiant(10,20))

print("I will pick a random number from 1 to 9, try to guess the single digit one by one")
print("The game ends when you get 1 HERO!")
while playing:
    guess = input("Give me your best guess! \n")
    if number == guess:
        print("You win the game!")
        print("The number is ", number)
        break
    else:
        print("Your guess isn't quite right. try again \n")
