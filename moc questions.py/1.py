"""
-create a class called employee where it has employee name, employee id,
date of join,sal
-make sal as protected access specifier
-create 7 objects and siore it in a list
-then save all the data into data types,
-before saving calculate the exprience if exprience is 3 years give 15% hike,
if 2 years give 10%, if 1 year give incentive of 2000 rupees.
"""
from datetime import datetime
class employee():
    def __init__(self,emp_name,emp_id,joining_date,sal):
        self.emp_name=emp_name
        self.emp_id=emp_id
        self.joining_date=joining_date
        self.__sal=sal
    def get_info(self):
        print(f"Name of the employee is-{self.emp_name},And ID of employee is {self.emp_id},emplloyee joined the company in {self.joining_date}")
    def get_sal(self):
        print("salary if the employee is ",self.__sal)
        return self.__sal
    
        

o1=employee("rahul","rahul@123","1-6-2022",3000)
o1.get_info()
o1.get_sal()
o2=employee("RAJU","RAJU@123","23-5-2023",2500)
o2.get_info()
o2.get_sal()
o3=employee("FARHAN","FARHAN@123","1-3-2020",4000)
o3.get_info()
o3.get_sal()
o4=employee("SONU","SONU@123","1-2-2024",18000)
o4.get_info()
o4.get_sal()
o5=employee("SAI","SAI@123","1-2-2019",40000)
o5.get_info()
o5.get_sal()
o6=employee("ANAS","ANAS@123","1-2-2016",180000)
o6.get_info()
o6.get_sal()
o7=employee("NABBU","NABBU@123","1-2-2018",100000)
o7.get_info()
o7.get_sal()

OBJECTS=[o1,o2,o3,o4,o5,o6,o7]
print(OBJECTS)

def exp(self):
    date=datetime.strptime(self.joining_date,"%y-%m-%d")
    





