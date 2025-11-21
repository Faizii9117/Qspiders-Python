# class employee ():
#     def __init__(self,name,id,sal):
#         self.__name=name
#         self.__id=id
#         self.__sal=sal
#     def get_name(self):
#         return self.__name
#     def get_id(self):
#         return self.__id
#     def get_sal(self):
#         return self.__sal
#     def set_name(self,name):
#         self.__name=name
#     def set_id(self,id):
#         self.__id=id
#     def set_sal(self,sal):
#         if (sal>=50000):
#             self.__sal=sal
#     def coding(self,pro):
#         print("I am coding with",pro)    

# o1=employee("raju","raju@123",51000)
# print(o1.get_name())
# print(o1.get_id())
# print(o1.get_sal())
# o1.set_name("sonu")
# o1.set_id("sonu@123")
# o1.set_sal(60000)
# print(o1.get_name())
# print(o1.get_id())
# print(o1.get_sal())

class car():
    def __init__(self,color,price,brand,model):
        self.__color=color
        self.__price=price
        self.__brand=brand
        self.__model=model

    def get_color(self):
        return self.__color
    def get_price(self):
        return self.__price
    def get_brand(self):
        return self.__brand
    def get_model(self):
        return self.__model
    def speed(self,speed):
        print("The max speed of the",self.__brand,self.__model,"is",speed)

o1=car("black",120000000000,"BMW","M7")
print(o1.get_brand())
print(o1.get_color())
print(o1.get_price())
print(o1.get_model())
o1.speed("500KM/HR")