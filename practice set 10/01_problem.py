# create a class "programmer" for storing information of few programmers working at Microsoft.

class Programmer:
    company = "microsoft"
    def __init__(self,name,salary,pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = Programmer("harry",120000,2456831)
print(p.name, p.salary, p.pin, p.company)