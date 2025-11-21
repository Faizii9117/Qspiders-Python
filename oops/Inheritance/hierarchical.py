# class bankAccount:
#     def __init__(self,balance):
#         self.balance=balance
#     def deposit(self,add):
#         self.add=add
#         self.balance=self.balance+add
#         print(add,"Amount Deposit succesfull!!","|Current Balance",self.balance)
#     def withdraw(self,amount):
#         if amount>self.balance :
#             print("Insufficent Funds !!!")
#         else:
#             self.balance=amount-self.balance
#             print(amount," withdraw success!!","|Current balance",self.balance )
#     def check_balance(self):
#         print(self.balance,"Is your current balance")
# class savingAccount(bankAccount):
#     def __init__(self, balance,intrest):
#         super().__init__(balance)
#         self.intrest=intrest
#     def Intrest(self):
#         intrest=self.balance*(self.intrest/100)
#         self.deposit(intrest)
#         print("Intrest added :",intrest)
#     def withdraw(self,money):
#         min_amount=500
#         if self.balance>min_amount:
#             self.balance=self.balance-min_amount
#             print( money,"Withdraw Success")
#         else :
#             print(self.balance,"is less than limit of withdraw :",min_amount)






# o1=bankAccount(2000)
# o1.check_balance()
# o1.deposit(1400)
# o1.withdraw(2000)
# o1.check_balance()

    
class animal:
    def sound(self):
        print("sound")
    def eating(self):
        print("eatting")
class cat(animal):
    def sound(self):
       print("moew-meow-meow")
    def eating(self):
        print("meat")
class dog(animal):
    def sound(self):
       print("bhow-bhow")
    def eating(self):
        print("bone")
class snake(animal):
    def sound(self):
       print("suu-sususu-su")
    def eating(self):
        print("Rat")


o1=dog()
o1.sound()
o1.eating()

