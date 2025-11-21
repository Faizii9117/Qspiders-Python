# insertion amethods

# 1) .append()
# 2). Extend()
# 3). insert()

l=["biriyani","chicken 65","chicken lolipop","chicken drumstick"]
print(l)

# append method 
# It adds element at the end of the list it can be a single value data type or collection dt

l.append(20+3j)
print(l)
# ['biriyani', 'chicken 65', 'chicken lolipop', 'chicken drumstick', (20+3j)]

l.append("chicken 555")
print(l)
# ['biriyani', 'chicken 65', 'chicken lolipop', 'chicken drumstick', (20+3j), 'chicken 555']

#Extend 
# it will add the iterable data at the last of the of the list 
# iterable data types means values which has index in it
l.extend("mogali")
# ['biriyani', 'chicken 65', 'chicken lolipop', 'chicken drumstick', (20+3j), 'chicken 555', 'm', 'o', 'g', 'a', 'l', 'i']
print(l)

# l.extend(10) #TypeError: 'int' object is not iterable
# print(l)

l.extend(["mogalai"])
# ['biriyani', 'chicken 65', 'chicken lolipop', 'chicken drumstick', (20+3j), 'chicken 555', 'm', 'o', 'g', 'a', 'l', 'i', 'mogalai']
print(l)

# insert
# insert is used to add the data in the list at any position 
# we can insert the data using the positions of the element
# insert method will accept both positive and negative value
l.insert(0,"burgur")
print(l)
# ['burgur', 'biriyani', 'chicken 65', 'chicken lolipop', 'chicken drumstick', (20+3j), 'chicken 555', 'm', 'o', 'g', 'a', 'l', 'i', 'mogalai']
l.insert(-2,"mandi")
print(l)


# Removal Methods
#1. pop()
#2. remove()
#3. clear()

#1. pop()
# By default the POP method will remove the last added element
# if we sepecify the index position then it will remove that element
# list_var.pop(position)

l.pop()
print(l)
# ['burgur', 'biriyani', 'chicken 65', 'chicken lolipop', 'chicken drumstick', (20+3j), 'chicken 555', 'm', 'o', 'g', 'a', 'l', 'mandi', 'i']
l.pop(-1)
l.pop(-3)
print(l)

l.pop(0)
print(l)
# ['biriyani', 'chicken 65', 'chicken lolipop', 'chicken drumstick', (20+3j), 'chicken 555', 'm', 'o', 'g', 'l', 'mandi']


#remove()
# it will remove the first occorance of the element in the list

# clear()
# it will remove the whole list
# after applying clear an empty list will be taken as an output


# sorting 
# 1. sort
# the list must be homogeneous list
# defaultly it will arrange in assending data
# l.sort()
print(l)

# l.sort(key=len)
print(l)

# 2.reverse()
#reverse function will reverse the string


# copy 
l=[1,2,3,4,[5,6]]
print(l)
l1=l.copy()
print(l1)
l[-1].append(3)
print(id(l[1]))  #140717096040920
print(id(l1[1]))  #140717096040920


# Deep copy
from copy import deepcopy

l=[1,2,3,4,[6,7,0]]
l1=deepcopy(l)
print(l)
l[-1].append(40)
print(l)
print(l1)
print(id(l))
print(id(l1))