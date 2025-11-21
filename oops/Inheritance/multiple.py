class parent_1:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def get_details(self):
        print(self.name,self.age)
class parent_2:
    def __init__(self,job,name,age):
        super().__init__(name,age)
        self.job=job
    def get_det(self):
        print(self.job)
class child(parent_1,parent_2):
    def ch(self):
        print("hello from child fun")


o1=child("raju",81,"developer")
# o1=child("developer")
o1.ch()
o1.get_details()
o1.get_det()       

# class iphone15:  #parent class
#     def camera(self):
#         print("good quality camera")
# class iphone16(iphone15): #single level
#     def battery(self):
#         print("improved battry backup")
# class iphone15_pro(iphone15): #hierarchical
#     def storage(self):
#         print("Increased storage")
# class iphone16_promax(iphone16): #multi-level
#     def charger(self):
#         print("Type-c charger Added")
# class iphone16_pro(): #parent class
#     def colors(self):
#         print("multiple colors intriduced")
# class iphone17_promax(iphone16_promax,iphone16_pro): #multiple 
#     def size(self):
#         print("increased size")

# o1=iphone17_promax()
# o1.camera()
# o1.battery()
# o1.storage()
# o1.charger()
# o1.colors()
# o1.size()

