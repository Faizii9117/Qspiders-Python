# class employee:
#     def __init__(self,name,id1,sal):
#         self.name=name
#         self.id1=id1
#         self.sal=sal

# e1=employee("faisu","fai@123",50000)
# print(e1.name,e1.id1,e1.sal)
# print("--"*10)
# e2=employee("raju","raju@123",60000)
# print(e1.name,e2.id1,e2.sal)

#what will happen if we add multiple values in single object
#what is the work flow of this program

# class employee:
#     def __init__(self):
#         self.name="faisu"
#         self.id1="faizu@123"
#         self.sal=37238321

# e1=employee()
# print(e1.name,e1.sal,e1.id1)

#WAPP to execute below uml diagram

# class book:
#     def __init__(self,name,no_of_pages,price):
#         self.name=name
#         self.no_of_pages=no_of_pages
#         self.price=price

#     def reading(self,name):
#         print("Reading : ",name)

# html=book("html",400,250)
# print(html.name,html.no_of_pages,html.price)
# html.reading(html.name)
# print("--"*10)

# python=book("python",800,1250)
# print(python.name,python.no_of_pages,python.price)
# python.reading(python.name)
# print("--"*10)    

# django=book("django",600,650)
# print(django.name,django.no_of_pages,django.price)
# django.reading(django.name)
# print("--"*10)    

class laptop:
    def __init__(self,name,price,color,ram):
        self.name=name
        self.price=price
        self.color=color
        self.ram=ram
    def playing(self,name,ram,):
        print("I am playing in",name,"laptop which has the ram of",ram)
    def coding(self,name,price,color,ram):
        print("coding in laptop with the features of :Name-",name,":Price-",price,":Color-",color,":Ram-",ram)


l1=laptop("lenove","20k","black","8gb")
print(l1.name,l1.price,l1.color,l1.ram)
print("--"*10)
l1.playing(l1.name,l1.ram)
print("--"*10)
l1.coding(l1.name,l1.price,l1.color,l1.ram)
print("--"*10)
