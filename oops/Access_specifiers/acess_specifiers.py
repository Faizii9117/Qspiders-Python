#Public Access Specifiers
# class emp:
#     def __init__(self,name,id):
#         self.name=name
#         self.id=id
    
# e1=emp("raju","raju@123")
# print(e1.name,e1.id)

#Private Access Specifiers
# class laptop:
#     def __init__(self,name,col):
#         self.__name=name
#         self.__col=col

#     def getName (self):
#         return self.__name
#     def getcol (self):
#         return self.__col
# o1=laptop("lenovo","black")
# print(o1.getName())
# print(o1.getcol()) 


# class car:
#     def __init__(self,name,col):
#         self.__name=name
#         self.__col=col
#     def __Getcarinfo(self):
#         return self.__name,self.__col
#     def getfun(self):
#         return self.__Getcarinfo()
    
# c1=car("BMW","black")
# print(c1.getfun())