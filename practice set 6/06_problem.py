marks = int(input("enter your marks: "))

if(marks<100 and marks>90):
    print("EX")
elif(marks<=90 and marks>80):
    print("A")
elif(marks<=80 and marks>70):
    print("B")
elif(marks<=80 and marks>70):
    print("C")
elif(marks<=70 and marks>60):
    print("D")
elif(marks<=50):
    print("F")

print("your marks is:",marks)
