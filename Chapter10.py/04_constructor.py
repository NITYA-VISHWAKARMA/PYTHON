
class Employee:
    language = "Py"
    salary = 120000     #class attributes

def __init__(self , name , salary , language):    #dunder method which is automatically called.
    print("I am nitya and i'm creating an object")

    def getInfo(self):
        print(f"The language is{language}. The Salary is {salary}")

    def greet(self):
        print("Good morning")


harry = Employee()
harry.name = "harry"     #this is an object/instance attribute
print(harry.name,harry.salary)
