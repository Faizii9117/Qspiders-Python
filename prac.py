#1. online payment system
# from abc import ABC, abstractmethod 
# class payment(ABC):
#     @abstractmethod
#     def make_payments(self):
#         pass    


# class credit_card(payment):
#     def __init__(self, amount,card_no):
#         self.amount=amount
#         self.card_no=card_no
#     def make_payments(self):
#         print("Processing ",self.amount," via Credit Card ending with", self.card_no)

# class UPI(payment):
#     def __init__(self, amount,upi_id):
#         self.amount=amount
#         self.upi_id=upi_id
#     def make_payments(self):
#         print("Processing ",self.amount ,"via UPI",(self.upi_id))

# class PayPal(payment):
#     def __init__(self, amount,mail):
#         self.amount=amount
#         self.mail=mail
        
#     def make_payments(self,):
#         print("Processing" ,self.amount,"via PayPal (mailto:",self.mail,")")


        
# o1=credit_card(1000,7822)
# o1.make_payments()
# o2=UPI(1000,"abc@23")
# o2.make_payments()
# o3=PayPal(56778,"faisal482@gmail.com")
# o3.make_payments()
     


# 2.library management system__________________________________________________________________________
# class Book():
#     def __init__(self,title,author,price):
#         self.title=title
#         self.author=author
#         self.price=price
#     def get_bookinfo(self):
#         # print(self.title,self.author,self.price)
#         return self.title,self.price

# class Ebook(Book):
#     def __init__(self, title, author, price,file_format):
#         super().__init__(title, author, price)
#         self.file_format=file_format
#     def get_info(self):
#         super().get_bookinfo()
#         print(f"Title of book is {self.title},author is{self.author} ,format={self.file_format}")

# class Printed_book(Book):
#     def __init__(self, title, author, price,weight,no_pages):
#         super().__init__(title, author, price)
#         self.weight=weight
#         self.no_pages=no_pages
#     def get_info(self):
#         super().get_bookinfo()
#         print(f"{self.title}[pages:{self.no_pages},weight:{self.weight}]-{self.price}")

# o1=Printed_book("HOW TO TALK","JOHN",1200,"1.5KG",120)
# o1.get_info()
# o2=Ebook("communucation",'shakespear',200,'pdf')
# o2.get_info()

# 3 Ride sharing app-----------------------------------------------------------------------------------
 
#4.claculatemarks and percentage
# def calculate_result(marks):
#     sum=0
#     count=0
#     for i in marks:
#         sum=sum+i
#         count=count+1
#     max_marks=count*100
#     percent=(sum/max_marks)*100

#     if percent>=90:
#         print("A")
#     elif percent>=75 and percent<=89:
#         print("B")
#     elif percent >=60 and percent<=74:
#         print("c")
#     elif percent <60:
#         print("f")
#     else:
#         print("invalid input !! ")
# calculate_result([70,70,70,70,70])

# # 5. calculator function 

a=int(input("enter the number 1:"))
operation=int(input("enter 1 for addition,2 for subtraction,3 for multiplication,4 for division"))
b=int(input("enter the number 2:"))
def calculator(a,b,operation):
    if operation ==1:
        return a+b
    elif operation ==2:
        return a-b
    elif operation ==3:
        return a*b
    elif operation ==4:
        return a/b
    else: 
        return"invalid input"
calculator(a,b,operation)
result=a,operation,b
print(result)
# 
# 6 Remove duplicates and sort======--------------------------------------------------------------------------
# def clean_list(number):
    
#     for i in number:
#         if number.count(i)==2:
#             continue
#         print(i)
# clean_list([10,20,30,10,2])
    

# #7. Find Even and odd numbers-----------------------------------------------------------------------------
# def  count_even_odd(nums):
#     count_even=0
#     count_odd=0
#     for i in nums:
#         if i%2==0:
#             count_even=count_even+1
#         else:
#             count_odd=count_odd+1
#     print(f"Even = {count_even}, Odd = {count_odd}")

# count_even_odd([10,11,12,2,14,6,7])
#_________________________________________________________________________________

# 8 find most repeated word in string
 



    