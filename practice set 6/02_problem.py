
marks1 = int(input("enter a number 1: "))
marks2 = int(input("enter a number 2: "))
marks3 = int(input("enter a number 3: "))

# check for total percentage
total_percentage = (100*(marks1+marks2+marks3))/300

if(total_percentage>=40 and marks1>=30 and marks2>=30 and marks3>=30):
    print("you are passed :", total_percentage)

else:
    print("you failed, try again next year:",total_percentage)

