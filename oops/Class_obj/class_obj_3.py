# class school:
#     schoolname="pyspiders"

#     def __init__(self,name,id):
#         self.name=name
#         self.id=id
#     def getstdinfo(self):
#         print(self.name+" "+self.id)

#     @classmethod
#     def getschoolinfo(cls):
#         print(school.schoolname)
#     @staticmethod
#     def feedback():
#         print("No current Feedback")

# o1=school("otp","A34")
# o1.getstdinfo()
# o1.getschoolinfo()
# o1.feedback()
# print("---"*10)
# o2=school("raju","raju@123")
# o2.getschoolinfo()
# o2.getstdinfo()
# o2.feedback()
        

#create a car with brand as a instance variable .
#after creating an object,dynamically add color="red"

class car:

    def __init__(self,name,color):
        self.name=name
        self.color=color

    def car_info(self):
        print("Name :",self.name+"||Color :"+self.color)

    def col_car(self,col):
        self.color=col

o1=car("bmw","Yellow")
o1.col_car("red")
o1.car_info()
print("--"*10)
o2=car("audi","Black")
o2.col_car("red")
o2.car_info()
