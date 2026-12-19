class Employee:
    language = "Py"
    salary = 120000     #class attributes

harry = Employee()
harry.name = "harry"     #this is an object/instance attribute
print(harry.name, harry.language ,harry.salary)

Rohan = Employee()
Rohan.name = "harry"
print(Rohan.name, Rohan.language ,Rohan.salary)

# here name is object attribute and salary and languageare attributes as they directly brlong to the  class.