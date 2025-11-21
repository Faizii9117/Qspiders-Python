'''tuple is a collection of homogeneus and heterogenus data enclosed with in paranthesis,seperated by commas.
tuple are immutable in nature slicing and indexing is same as list,it is an order data type'''

t=(1,2,3,4,4,5,6,6,90)
print(t)  #(1, 2, 3, 4, 4, 5, 6, 6, 90)


# Indexing in Tuple
t=("Andhra pradesh","telengana","uttar pradesh","goa","tamil nadu","Karnataka",
   "odisa","asaam","west bengal","maharashtra","himachal pradesh","gujrat","punjab"
   ,"kerala","j&k","rajasthan")

print(t[7])   #asaam
print(t[-6]) #himachal pradesh
print(t[3])   #goa
print(t[2:-3])
('uttar pradesh', 'goa', 'tamil nadu', 'Karnataka', 'odisa', 'asaam', 'west bengal', 'maharashtra', 'himachal pradesh', 'gujrat', 'punjab')

# indexing
# it returns the position of the specified element of its first occurance

t=("miapur","lbnagar","moosapet","punjugatta","erum manzil","khaiatabad","miapur",
   "lakdi-ka-pull","assembly","nampally","gandhi bhavan","osmania collage")
print(t.index("miapur")) #0
print(t.index("miapur",1)) #6
print(t.index("miapur",2,-3)) #6
print(t.index("nampally")) #9
# print(t.index("nampaly"))  #ValueError: tuple.index(x): x not in tuple

# count
print(t.count("miapur")) #2
# print(t.count("miapur",2,5)) #TypeError: tuple.count() takes exactly one argument (3 given)

print(tuple())  #()


a=(10)
b=(10,)
print(a)
print(b)