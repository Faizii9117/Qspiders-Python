# dictionary:it is a collection  of datatypes which is in the form of key and value pair.
# keys are unique or keys can't be duplicate,values can be any typ of data.
# it does'nt support indexing or slicing
# each key is the single element values can accessed each is the single element 
# values can be accessed only using key 
# keys must be immutable or hashable
# only keys are mutable and dictionary is immutable

# A dictionary is a collection of key-value pairs. It is unordered (before Python 3.7), mutable, and indexed by keys (not numeric positions).
# Keys:

# Must be unique (no duplicates allowed).

# Must be immutable (e.g., int, str, tuple, but not list or dict).

# Keys are hashable.
# Values:

# Can be any data type (even other dictionaries, lists, etc.).

# Can be duplicate or mutable.

# Indexing and Slicing:

# Dictionaries do not support indexing or slicing like lists or strings.

# You access values using keys, not position/index.

# Mutability:

# Dictionaries are mutable – you can add, update, or delete items.

# Keys must be immutable, but the dictionary itself is mutable.

d={'a':"apple","b":"banana","c":"cappachino","d":"dog","e":"elephant","f":"friends","g":"girlfriend","h":"happy","i":"iphone","a":"aeroplane"}
print(d)
print(type(d))

print(d['a'])
print(d["i"])
print(d["e"])

# d={"apps":["whatsapp","instagram","youtube","facebook","twitter"],"web-application":["amazon.in","spotify.com","myntra.com","olx.com","chathtp.com"],"car":{"tata":["curve","punch","nexon","harrier","land rover","defender"],"suzuki":["alto","swift","Ertiga","baleno","dzire"],"bikes":{"RE":["classic-350","hunter-350","Bullet-350","super-meteor","GT","interceptor",],"hero":["xpulse","splender+","GLAMOUR"]}}}
# print(d["car"])

# print(d.get("apps"))
# print(d.get("bikes"))
# print(d.get("bikes").get("hero"))

# Update ()
# syntax = dict_var.update(**kwrgs)
#**kwrgs must be like key = value


d.update(j="jagannath")
d.update(r="reddy",s="sagar")
print(d)

# removal methods
# 1) pop()
#syntax dict_var.pop(key)
# d.pop() #TypeError: pop expected at least 1 argument, got 0
d.pop("s")
d.pop("r")
print(d)


print(d.pop('c')) #capachino
# it returns the value of the key which is poped


#2.) popitems()
# it deletes the last entered value in the dictionary
print(d.popitem())   #('j', 'jagannath')
print(d.popitem())   #('i', 'iphone')

print(dir(dict))
['__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__',
'__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__',
'__getitem__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__',
'__ior__', '__iter__', '__le__', '__len__', '__lt__', '__ne__', '__new__', '__or__', 
'__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__ror__', '__setattr__', 
'__setitem__', '__sizeof__', '__str__', '__subclasshook__', 'clear', 'copy', 'fromkeys'
, 'get', 'items', 'keys', 'pop', 'popitem', 'setdefault', 'update', 'values']



# abstraction is the 