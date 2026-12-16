import random
'''
snake = 1
water = -1
gun = 0

'''
computer = random.choice([1 ,0,-1])
youStr = input("enter you choice: ")
youDict = {"s": 1, "w": -1, "g": 0 }
reverseDict = {1 : "snake", 0 : "gun", -1 : "water"}

you = youDict[youStr]
print(f"you chose: {reverseDict[you]}\nyou computer: {reverseDict[computer]}")

if(computer == you):
    print("its a draw")

else:
    if(computer == -1 and you == 1):
        print("you Win!")

    elif(computer == -1 and you == 0):
        print("you Win!")

    elif(computer == -1 and you == -1):
        print("you lose!")

    elif(computer == 0 and you == -1):
            print("you lose!")

    elif(computer == 0 and you == -1):
            print("you lose!")

    elif(computer == 0 and you == 1):
            print("you lose!")

    else:
        print("something went wrong")





    
    




    