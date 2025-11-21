# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def getperson_info(self):
#         print(self.name,self.age)

# class employee(person):
#     def __init__(self,name,age,id,sal):
#         super().__init__(name,age)
#         self.id=id
#         self.sal=sal
#     def getemp_info(self):
#         super().getperson_info()
#         print(self.name,self.age,self.id,self.sal)

# o1=employee("raju",19,"raju@123",727983792)
# # o1.getperson_info()
# o1.getemp_info()

# print("---"*10)

# class animal:
#     def __init__(self,warmblood,canswim):
#         self.warmblood=warmblood
#         self.canswim=canswim
#     def getinfo(self):
#         print(self.warmblood,self.canswim)

# class cat(animal):
#     def __init__(self,warmblood,canswim,meowfrequently):
#         super().__init__(warmblood,canswim)
#         self.meowfrequently=meowfrequently
#     def details(self):
#         super().getinfo()
#         print(self.canswim,self.warmblood,self.meowfrequently)

# o1=cat("no","no","yes")
# o1.details()

# print("---"*10)
# class bird:
#     def __init__(self,warmblood,canswim,canfly):
#         self.warmblood=warmblood
#         self.canswim=canswim
#         self.canfly=canfly
#     def geTInfo(self):
#         print(self.warmblood,self.canswim,self.canfly)

# class duck(bird):
#     def __init__(self,warmblood,canswim,canfly,color,age):
#         super().__init__(warmblood,canswim,canfly)
#         self.color=color
#         self.age=age
#     def details(self):
#         super().geTInfo()
#         print(self.warmblood,self.canswim,self.canfly,self.color,self.age)

# o1=duck("yes","yes","yes","white","6-months")
# o1.details()


class vehicle:
    def __init__(self,name,model,year,milage):
        self.name=name
        self.model=model
        self.year=year
        self.milage=milage
    def start_engine(self):
        print("Engen started")
    def stop_engine(self):
        print("Engine stopped")
    def get_details(self):
        print(self.name,self.model,self.year,self.milage)

class car(vehicle):
    def __init__(self, name, model, year, milage,num_doors,fuetype):
        super().__init__(name, model, year, milage)
        self.num_doors=num_doors
        self.fueltype=fuetype

    def open_trunk(self):
        print("-"*10,"constructor call using inheritance","--"*10)
        super().get_details()
        print("--"*10,"Function call using single level inheritance","-"*10)
        self.start_engine()
        self.stop_engine()
        print("--"*10,"open trunk function","--"*10)
        print("trunk opened")
        print("----"*20)



o1=car("bmw","m7",2025,"5km/hr",4,"diesel")
o1.open_trunk()
