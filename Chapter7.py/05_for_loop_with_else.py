# l =[1,7,8]

# for item in l:
#     print(item)
# else:
#     print("done") # this is printed when the loop exhausts




# The break statement
# 'break' is used to come out of the loop when encounterd. It instructs rhe program to exit the loop now.

# for i in range(100):
#     print(i)

for i in range(100):
    if(i == 34):
        break    # exit the loop right  now
    print(i)

# the continue statement
# 'continue' is used to stop the current iteration of the loop and continue with the next one.It instructs the program to "skip this iteration"

for i in range(100):
    if(i == 34):
     continue   # skip this iteration, if i is 34, the iteration is skipped.
    print(i)

