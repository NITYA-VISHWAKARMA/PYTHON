# Create a class with a class attribute a; create an object from it and set 'a' directly using object.a = o.Does thsi change the class attribute ?

class demo:
    a = 4

o = demo()
print(o.a)  #Prints the class attribute beacaus instance attribute is not a present
o.a = 0    # Instance attribute is set
print(o.a) # Prints the Instance attribute because it is present.
print(demo.a)   # prints the class attribute