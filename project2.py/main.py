# we are going to writa program that generates a random number and asks the user to guess it.

# if the players guess is higher than the actual number, the program diplays "lower number please".similarly, if the usr guess is to low, the program prints "higher number please" when the user guesses the correct number,the progra m displayes the number of guesse the player used to arrive at the number.

import random
n = random.randint(1,100)
a = -1
guesses = 1
while(a != n):
    a=int(input("guess the number: "))
    if(a>n):
       print("lower number please")
       guesses+=1
    elif(a<n):
        print("higher number please")
        guesses+=1
print(f"you have guesses the number {n} corectly in {guesses} attempts")


a = int(input("guess the number:"))