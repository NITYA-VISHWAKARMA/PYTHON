class Employee:
    language = "Py"
    salary = 120000     #class attributes

harry = Employee()
harry.language = "java"     #this is an object/instance attribute
print(harry.language,harry.salary)


# here name is object attribute and salary and languageare attributes as they directly brlong to the class.

# Note- Instance attributes take prefernce over class attributes during assignment & retrieval.