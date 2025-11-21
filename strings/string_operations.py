
#string Slicing
a="hello world"
'''
                            var space      |   value space
                                                0 1 2 3 4 5 6 7 8 9 10
                                                h e l l o   w o r l d
                                              -11-10-9-8-7-6-5-4-3-2-1

'''
# indexing 0 to len(var)
print(len(a))


# slicing
s="sai alias otp"

# syntax var[string index : ending index : stop value]
# note ending index value is always excluded
print(s[4:9]) #alias

# -ve indexing starts from -len(var) tp -1
s="Yesterday sai went to sir madam movie"
# print(s[0:9])
# print(s[10:13])
# print(s[14:18])
# print(s[19:21])
# print(s[22:25])
# print(s[26:31])
# print(s[32::])
# print(s[::-1])
# print(len(s))

new=(s[0:9])
new1=(s[10:13])
new2=(s[14:18])
new3=(s[19:21])
new4=(s[22:25])
new5=(s[26:31])
new6=(s[32::])
print(new[::-1],new1[::-1],new2[::-1],new3[::-1],new4[::-1],new5[::-1],new6[::-1])
# built in functions in str
print(dir(str))
# ['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__',
#   '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__',
#   '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__',
#   '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__',
#   '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__',
#   '__sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold',
#   'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format'
#   , 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal',
#   'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', ''
#   'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 
#   'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 
#   'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 
#   'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate',
#   'upper', 'zfill']



# count
s="Tonight we go for a party"
print(s.count('a')) #2
s=" india is my country all indians are my brothers and sisters and i am proud of it "
s1="Dont trouble the trouble, if you trouble the trouble then trouble eill trouble you I am not the trouble i am the truth"
print(s.count('n'))
print(s1.count('trouble'))
print(s1.count('trouble',-30,-1))
print(s1.count('trouble',29,-30))

# index
#syntax var.index('substr','si,ei)

print(s1.index('e')) #11
print(s1.index('e',13)) #15

# rindex
# syntax var.index('substr',SI,ED)
print(s1.rindex('o')) #98


#find
#syntax var.find(substr','SI,ED)
# it will not give an error it will return -1

#rfind
#syntax var.find(substr','SI,ED)

# REPLACE()
# syntax var.replace('old str','new str','count')
print(s1.replace('trouble','fire'))
print(s1.replace('a','❤️'))

#split
print(s.split())
# syntax var.split('substr',max-split)
# ['india', 'is', 'my', 'country', 'all', 'indians', 'are', 'my', 'brothers', 'and', 'sisters', 'and', 'i', 'am', 'proud', 'of', 'it']
