# """
# # Abstraction  
# -----------------------------------------------------------------------------------
# Hiding the complexity of a feature and displaying only required things to the end
# user is called abstraction 

# example:- TV remote,ATM M/C
# to acheive the abstraction we have to import "abc" ModuleNotFoundError
# ----------------------------------------------------------------------------------

# abc -----> Abstract Base class
# Import ABC,abstractmethod

# ------------------------------------------------------------------------------------
# ABSTRACT class
# -----------------------------------------------------------------------------------
# * Any class which has abstract method or concrete method is called abstract class
# * Since it has aabstract class where we dont provide any implementation
# * All the implementations will be done n sub-class the methods/variables should be as in abstract calss
# * We should create object for sub class
# * If we try to create abstrat class we will be returning with  error

# from abc import import ABC,abstractmethod
# class sample(ABC):
#     @abstractmethod
# def method(self):
# ----------------------------------------------------------------------------------------------------------------
# Concrete class
# ----------------------------------------------------------------------------------
# * Any class which has concrete method is called concrete class.
# * This is also called as implementation
# Class Classname:      # concrete class
#     def method(self):      #concrete method
#         stmts
# Note :
# ===================================================================================
# We can acheive Abstraction using Inheritance and Method overriding
# -----------------------------------------------------------------------------------
# """


# # from abc import ABC,abstractmethod

# # class sample(ABC):
# #     @abstractmethod
# #     def method(self):
# #         pass
# # obj=sample()
# # # TypeError: Can't instantiate abstract class sample without an implementation for abstract method 'method'

# # we can create object for abstract calss

# from abc import ABC , abstractmethod

# class sample(ABC):
#     @abstractmethod
#     def method(self):
#         pass

# class demo(sample):
#     def method(self):
#         print("this is a method from concrete class")

# obj=demo()
# obj.method()  
# # print(obj.method())
# #this is a method from concrete class

# #ex2

# class animal(ABC):
#     @abstractmethod
#     def sound(self):
#         ...

# class dog(animal):
#     def sound(self):
#         return "barks"
    
# class cat(animal):
#     def sound(self):
#         return "meow"
    
# cat = cat()
# dog = dog()
# print(cat.sound())
# print(dog.sound())


# #ex3
# class instagranlogin(ABC):
#     @abstractmethod
#     def username(self,un):
#         ...

#     @abstractmethod
#     def password(self,pswd):
#         ...

# class user(instagranlogin):
#     def username(self, un):
#         print("username is valid")

# def password(self,pswd):
#     min_len=8
#     max_len=15

#     uc=0
#     lc=0
#     sc=0
#     num=0
#     space=0

#     for i in pswd:
#         if i.isdigit():
#             num+=1
#         elif i.islower():
#             lc+=1
#         elif i.isupper():
#             uc+=1
#         elif i.isspace():
#             space +=1
#         else:
#             sc+=1

#     if uc>=1:
#         if lc>=1:
#             if sc>=1:
#                 if num>=1:
#                     if len(pswd)>=min_len:
#                         if len(pswd)>=max_len:
#                             if space ==0:
#                                 print("password is valid")
#                             else:
#                                 print("password should not contain space")
#                         else:
#                             print("password should not exeed 15 char")
#                     else:
#                         print("minimum length of password should be greater than 8")
#                 else:
#                     print("password should contain combination of number and character")
#             else:
#                 print("atleast 1 special character should be required")
#         else:
#             print("atleast 1 lower case character should be required")
#     else:
#         print("atleast 1 Uppercase character should be required")


# def login(self,un,pswd):
#     self.username(un)
#     self.password(pswd)

# obj=user()
# obj.login("rahul","rahul@123")


# # obj1 = instagranlogin()


# class company:
#     c_name='google'
#     _sal='13lpa' 

# print(company.sal)

from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass

class car(vehicle):
    def start(self):
        print("car starting")
    def stop(self):
        print("car has stopped")

class bike(vehicle):
    def start(self):
        print("bike started")
    def stop(self):
        print("bike has stopped")

o1=car()
o1.stop()
o1.start()
o2=bike()
o2.start()
o2.stop()
