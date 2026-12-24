# WAP to print the following star pattern.
# *
# ***
# *****   for n = 3

T = int(input("Enter the number: "))
for i in range(1,T+1):
    print(" " * (T-i), end=" ")
    print("*" * (2*i-1), end=" ")
    print(" ")



