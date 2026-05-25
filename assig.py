# x = "programming"
# y = 'm'
# for i in range (len(x)):
#     if x[i]==y:
#         print(i)

# y = "hello world from python"
# y=y.split()[::-1]
# y=" ".join(y)

# print(y)


# x="hello everyone lets learn python"
# print(" ".join(x.split()[::-1]))


# x="python learn lets everyone hello"
# rev=" ".join(reversed(x))
# print(rev)

# Q.4 delete test

# A = "This is a string for testing"
# # A=A.split()
# A=A.replace("test","")
# print(A)

# Q.5 Unique chracters

# S="programming"
# for ch in S:
#     if S.count(ch)==1:
#         print(ch, end=" ")

# E="programming"
# unique = []
# for ch in E:
#     if ch not in unique:
#         unique.append((ch))
# print(unique)

# SET (data Structure)

# set stroes only unique element.
# value will not be immutable.
# set stores -int ,float, tuple,boolean values.
# u can't store set beacuse set is mutable.
# u can'y find value through index.
# set is unoordered and no indexing.
# set used {}.
# set cannot used duplicate values.
# update nhi ho sakta because update needs index and set does not contain index.
# empty {} represent dictionary.

# create set

# st = set()
# st1= {}
# print(type(st))
# print(type(st1))
# st3 = {1,2,3,4,5,'hello',3,5}
# declaration ke time pe aap repeat value de sakte h but store vo single value hi karta h 
# print(st3)
# for i in st3:
    # element ko access karne ke liye
#     print(i)
# for i in st3:
    # ek line me print karne ke liye 
    # print(i,end=" ")

st3 = {1,2,3,4,5,'hello',3,(3,4,5,6)}
# immutable value ko accept nhi karega 

# delete
# 1.remove - element present hoga to delete karega nhi h to error throw karega 
# 2.discard - element present hoga to delete karega nhi h to kuch bhi show nhi hoga
# st4 = {1,2,3,4,5,6,78,56}
# st4.remove(30)
# st4.discard(90)
# print(st4)
# del st4
# print(st4)
# append ki jagah add use karte h
# 
# st3.add(20)
# st3.add((20,3,4))
# st3.update((50,72,4))
# print(st3)
# st={1,2,3,4}
# st.add((3,4,5))
# print(st)
# s={1,2,3,4,5}
# s1={3,4,5,6,7,8}
# print("union",s|s1)
# print("intersection",s&s1)
# print("difference",s-s1)
# print("Symmetric difference",s^s1)

# Q.1 intersection 

# s1 = {1,2,3,4,5}
# s2 = {4,5,9,2,90}
# print("intersection",s1&s2)

# Q.2 Symmetric diference

# s3 = {10,20,30,40}
# s4 = {30,40,50,60}
# print("Symmetric difference", s3^s4)

# Q.3 contained elements

# s4 = {1,2,3}
# s5 = {1,2,3,4,5}
# # print("Union",s4|s5)
# for i in range(len(s4)):
#     if i in s5:
#         print("true")
#     else:
#         print("false")

# Q.4 new set

A= {2,4,6}
B= {1,3,5}
st = set()
print("union",A|B)
print(st)