# class ATM :
#     def __init__(self,bank_name,account_holder,account_no):
#         self.__bank_name=bank_name
#         self.__account_holder=account_holder
#         self.__account_no=account_no
#     def getname(self):
#         return self.__bank_name
#     def getacholder(self):
#         return self.__account_holder
#     def get_acno(self):
#         return self.__account_no
#     def withdraw(self,amount):
#         print(amount,"withdraw success !!")
#     def setbank_name(self,name):
#         self.__bank_name=name
#     def setac_holder(self,ac_holder):
#         self.__account_holder=ac_holder
#     def setac_no(self,AC_no):
#         self.__account_no=AC_no


# o1=ATM("SBI","raju",1234567)
# print(o1.getname())
# print(o1.getacholder())
# print(o1.get_acno())
# o1.withdraw(123333)
# print("--"*10)
# o1.setbank_name("kotak")
# o1.setac_holder("sonu")
# o1.setac_no(1234567)
# print(o1.getname())
# print(o1.getacholder())
# print(o1.get_acno())

# class bag :
#     def __init__(self,name,price,col):
#         self.__name=name
#         self.__price=price
#         self.__col=col
#     def getname(self):
#         return self.__name
#     def getprice(self):
#         return self.__price
#     def getcol(self):
#         return self.__col
#     def insrt(self,name):
#         print("Keep my ",name,"Laptop in my",self.__name)
#     def set_name(self,n_name):
#         self.__name=n_name
#     def set_price(self,n_price):
#         self.__price=n_price
#     def set_col(self,n_col):
#         self.__col=n_col

# o1=bag("skybag",2000,"blue")
# print(o1.getname())
# print(o1.getprice())
# print(o1.getcol())
# o1.insrt("lenovo")
# print("--"*10)
# print(o1.set_name("adidas"))
# print(o1.set_price(3000))
# print(o1.set_col("navy_blue"))
# print(o1.insrt("lenovo"))



# class hi:
#     def __init__(self):
#         return "hello"
    
# o1=hi
# print(o1)

# class company :
#     c_name="hcl"
#     c_loc="bangluru"

#     def __init__(self,emp_name,emp_id,sal):
#         self.emp_name=emp_name
#         self.emp_id=emp_id
#         self.__sal=sal
#     @property
#     def sal(self):
#         return __sal
#     @sal.setter
#     def sal(self,new_sal):
#         self.__sal=new_sal

# ob1=company("rahul","hcl_19",90000)
# ob1.sal=950000
# print(ob1.sal)

class A:
    def __init__(self,a):
        self.a=a
ob1=A(10)
ob2=A(20)
print(dir(ob1))
print(dir(ob2))