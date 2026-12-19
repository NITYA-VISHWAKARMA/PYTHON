class Employee:
    language = "Py"
    salary = 120000     #class attributes

    def getInfo():
        print(f"The language is{language}. The Salary is {salary}")

    def greet(self):
        print("Good morning")


harry = Employee()
harry.language = "java"     #this is an object/instance attribute
print(harry.language,harry.salary)

# harry.getInfo()
harry.greet()

