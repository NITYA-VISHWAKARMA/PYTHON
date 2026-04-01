T=('apple','banana','cherry','mango','grape')
print('created tuple is :',T)
print('second fruit is :',T[1])
print('from 2-5 fruits are :',T[2:5])
print('list of all items in tuple :')
for X in T:
    print(X)
    if'apple' in T:
        print("yes,'apple' is in the fruits tuple")
        print("length of tuple is :",len(T))
