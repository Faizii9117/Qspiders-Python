'''it is a collection of unique elements seperated by comma within flower braces
it will not support duplicate values,sets are mutable in nature but the elements 
inside the sets are immutable,they are unordered datatype .sets will not support indexing or slicing.
default value of set is set()
'''
# set
a=set()
print(type(a))

s={"wonderla","manali","golkonda","charminar","tank bund","birla temple","museum"
   ,"dlf","cable bridge","hi-tech city","araku","ooty","goa","pondicherry","taj mahal"
   ,"ladakh","mysore palace","kodaikanal"}
print(s)
{'birla temple', 'charminar', 'cable bridge', 'hi-tech city', 'tank bund', 
 'museum', 'pondicherry', 'araku', 'ladakh', 'goa', 'wonderla', 'golkonda', 
 'mysore palace', 'kodaikanal', 'manali', 'ooty', 'dlf', 'taj mahal'}
#operations
# add
s={1,2,3}
s1={3,4}



#union
# syntax:-set_var.union(iterable)

s={12,3,4,6,78,4,3,2}
s1={2,12,12,33,44,1,321,2,4}
s2={12,23,32,7,4,2,12,1,232,1}
print(s.union(s1))
{321, 2, 3, 4, 33, 6, 1, 12, 44, 78}
print(s.union(s2))
{32, 1, 2, 3, 4, 6, 7, 232, 12, 78, 23}
print(s1.union(s2))
{32, 321, 33, 2, 4, 1, 7, 232, 12, 44, 23}
print(s2.union(s2))
{32, 1, 2, 4, 7, 232, 12, 23}
print(s.union(s1,s2))
{32, 321, 2, 3, 4, 33, 6, 1, 7, 232, 12, 44, 78, 23}


#intersection
# syntax:-set_var.intersection(iterable)
s={12,3,4,6,78,4,3,2}
s1={2,12,12,33,44,1,321,2,4}
s2={12,23,32,7,4,2,12,1,232,1}

print(s.intersection(s1))#{2, 4, 12}
print(s.intersection(s2))#{2, 4, 12}
print(s1.intersection(s2))#{1, 2, 4, 12}
print(s.intersection(s1.intersection(s2))) # {2, 4, 12}


#difference
#it returns the elements from the base set
#syntax:- setvar.difference(iterable)

s={12,3,4,6,78,4,3,2}
s1={2,12,12,33,44,1,321,2,4}
s2={12,23,32,7,4,2,12,1,232,1}

print(s.difference(s1))#{78, 3, 6}
print(s.difference(s2))#{78, 3, 6}
print(s1.difference(s))#{321, 44, 1, 33}
print(s2.difference(s))#{32, 1, 7, 232, 23}
print(s2.difference(s1.difference(s)))#{32, 2, 4, 7, 232, 12, 23}


#Symmetric_difference
#it returns the set of all non common elements from the given sets

s={12,3,4,6,78,4,3,2}
s1={2,12,12,33,44,1,321,2,4}
s2={12,23,32,7,4,2,12,1,232,1}

print(s.symmetric_difference(s1))#{321, 33, 3, 1, 6, 44, 78}
print(s1.symmetric_difference(s2))#{32, 321, 33, 7, 232, 44, 23}
print(s.symmetric_difference(s2))#{32, 1, 3, 6, 7, 232, 78, 23}

s={12,3,4,6,78,4,3,2}
s1={2,12,12,33,44,1,321,2,4}
s2={12,23,32,7,4,2,12,1,232,1}

s.intersection_update(s1)
print(s)#{2, 4, 12}
s2.intersection_update(s1)
print(s2)#{1, 2, 4, 12}

s={12,3,4,6,78,4,3,2}
s1={2,12,12,33,44,1,321,2,4}
s2={12,23,32,7,4,2,12,1,232,1}

s.symmetric_difference_update(s1)
print(s)#{321, 3, 1, 33, 6, 44, 78}
s1.symmetric_difference_update(s2)
print(s1)#{32, 321, 33, 7, 232, 44, 23}



print(dir(set))


# adding()
# 1)add
s={1,2,4,5,7}
s.add(10)
s.add("hello")
s.add(10+2j)
s.add(False)
print(s)
# {False, 1, 2, 4, 5, 7, 10, (10+2j), 'hello'}

s=set()
s.add("monday")
s.add("tuesday")
s.add("wednesday")
# s.add(["friday","saturday"])
s.add(("friday","saturday"))
# {'wednesday', ('friday', 'saturday'), 'monday', 'tuesday'}
# s.add({"monday","tuesday","wednesday","thursday"})
print(s)

# update
# Syntax:set_var.update(iterable)
s={"january"}
s.update("february")
# {'e', 'r', 'y', 'january', 'u', 'a', 'b', 'f'}
# s.update(10)    
# #TypeError: 'int' object is not iterable
s.update([10,20])
# {'y', 'a', 'r', 'u', 10, 'b', 20, 'january', 'e', 'f'}
s.update({"march","june","july"})
# {'u', 'e', 'a', 10, 'july', 'march', 'f', 20, 'january', 'b', 'june', 'y', 'r'}
print(s)

# removal
s={"python","css","JavaScript","HTML","c++","c#","sql","r","ruby","java","C","pearl"}
# {'c#', 'c++', 'java', 'C', 'css', 'python', 'pearl', 'sql', 'ruby', 'HTML', 'JavaScript', 'r'}
s.remove("C")
# {'ruby', 'c#', 'HTML', 'sql', 'r', 'c++', 'python', 'css', 'JavaScript', 'pearl', 'java'}
s.remove("java")
# {'c++', 'pearl', 'JavaScript', 'python', 'r', 'ruby', 'sql', 'css', 'HTML', 'c#'}
# s.remove("HTML","python") 
# TypeError: set.remove() takes exactly one argument (2 given)
# s.remove()
# TypeError: set.remove() takes exactly one argument (0 given)
print(s)

# discard
# it will not through any error
s={"python","css","JavaScript","HTML","c++","c#","sql","r","ruby","java","C","pearl"}
# {'HTML', 'c++', 'python', 'ruby', 'css', 'java', 'sql', 'c#', 'pearl', 'C', 'r', 'JavaScript'}
s.discard("pearl")
# {'css', 'python', 'c++', 'r', 'JavaScript', 'ruby', 'c#', 'C', 'sql', 'HTML', 'java'}
s.discard(" ")
# {'r', 'ruby', 'JavaScript', 'python', 'c#', 'C', 'sql', 'c++', 'css', 'java', 'HTML'}
s.discard("rust")
# s.discard("HTML","python")
# TypeError: set.discard() takes exactly one argument (2 given)
# s.discard()
# TypeError: set.discard() takes exactly one argument (0 given)
print(s)
# discard and remove none value and pop will return pop value

# pop()
s={"python","css","JavaScript","HTML","c++","c#","sql","r","ruby","java","C","pearl"}
# {'pearl', 'sql', 'r', 'java', 'C', 'python', 'ruby', 'HTML', 'JavaScript', 'css', 'c++', 'c#'}
s.pop()
# {'C', 'JavaScript', 'java', 'HTML', 'sql', 'r', 'pearl', 'python', 'c#', 'c++', 'ruby'}
s.pop()
# {'c#', 'python', 'ruby', 'C', 'c++', 'JavaScript', 'pearl', 'r', 'css', 'HTML'}
s.pop()
# {'python', 'r', 'pearl', 'JavaScript', 'ruby', 'c++', 'css', 'HTML', 'C'}
s.pop()
# {'JavaScript', 'css', 'HTML', 'r', 'ruby', 'pearl', 'sql', 'c#'}
s.pop()
# {'C', 'pearl', 'css', 'ruby', 'sql', 'JavaScript', 'HTML'}
s.pop()
# {'sql', 'c++', 'r', 'JavaScript', 'HTML', 'C'}
s.pop()
# {'ruby', 'python', 'sql', 'c++', 'JavaScript'}
s.pop()
# {'HTML', 'c#', 'r', 'ruby'}
s.pop()
# {'ruby', 'JavaScript', 'pearl'}
s.pop()
# {'r', 'pearl'}
print(s)

# clear()
s={"python","css","JavaScript","HTML","c++","c#","sql","r","ruby","java","C","pearl"}
s.clear()
print(s)
# set()