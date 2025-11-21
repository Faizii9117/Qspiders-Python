s="hello world"
print(s)
s='hello world'
print(s)
# s='happy fathers's day'    SyntaxError: unterminated string literal (detected at line 5)
s="happy father's day"
print(s) # happy father's day

# s="my name is "rahul""
s='my name is "rahul"'
print(s) # my name is "rahul"

s='''India is my country,all indians are my brothers and sisters and i am proud of it '''
print(s)

print(dir(str))
['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', 
'__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__',
'__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__',
'__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', 
'__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__',
'__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode', 
'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 
'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 
'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 
'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 
'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill']

print(len(dir(str)))  #81


# string operations 
#addition 
a="hello "
b="world"
print(a+b) 
#hello world


#substraction
# a="hi"
# b="Wassup"
# print(a-b)
# Traceback (most recent call last):
#   File "c:\Users\Sk Nabeel\OneDrive\Desktop\qspier python\strings.py", line 40, in <module>
#     print(a-b)
#           ~^~
# TypeError: unsupported operand type(s) for -: 'str' and 'str'


#Multiplication
# a="shaikh"
# b="Faisal"
# print(a*b)

# Traceback (most recent call last):
#   File "c:\Users\Sk Nabeel\OneDrive\Desktop\qspier python\strings.py", line 54, in <module>
#     print(a*b)
#           ~^~
# TypeError: can't multiply sequence by non-int of type 'str'

#division
# a="hi"
# b="hello"
# print(a/b)
# Traceback (most recent call last):
#   File "c:\Users\Sk Nabeel\OneDrive\Desktop\qspier python\strings.py", line 65, in <module>
#     print(a/b)
#           ~^~
# TypeError: unsupported operand type(s) for /: 'str' and 'str'

#Modulus

# a="he-"
# b="he"
# print(a%b)
# Traceback (most recent call last):
#   File "c:\Users\Sk Nabeel\OneDrive\Desktop\qspier python\strings.py", line 76, in <module>
#     print(a%b)
#           ~^~
# TypeError: not all arguments converted during string formatting

