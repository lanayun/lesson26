import random
name = input("please enter your name:")
print(F"hi {name}")
repeat = 1
while repeat == 1:
    answer = input("how about playing a game?(Y/N)")
    if answer == "Y" or "y" or "yes" or "Yes":
        break

    elif answer == "N" or "n" or "no" or "No":
        break
        exit()
    else:
        print("please enter Yes or No ")
def game():
    print("i will make the number from 1 to 100 and you need to guess the number in 6 chance!")
    print("when you will say the num ber i'll say is it bigger or smaller.")
    comp = random.randint(1,100)
    print()
    hint = input(("do you want a hint?"))
    if hint == "Y" or "y" or "yes" or "Yes":
        if comp %2 == 0:
            print("the number is even")
        else:
            print("the number is odd")
    elif hint == "N" or "n" or "no" or "No":
        print("okay")

    print()

    nkl = True
    chance = 0
    while nkl:
        print(F"you have {6-chance} chances")
        player = int(input("your number is:"))
        if chance == 6:
            print("you used all your chance!")
            are = input("do you want to play again?(Y/N)")
            if are == "Y":
                nkl = False
                game()
            else:
                nkl = False
        if player == comp:
            print("you win!")
            are = input("do you want to play again?(Y/N)")
            if are == "Y":
                nkl = False
                game()
            else:
                nkl = False
        elif player >comp:
            print("your number is greater then mine.")
            chance+=1
        else:
            print("your number is smaller then mine.")
            chance+=1
        print()
game()