# positional arguments

#1
def car(name,color,price):
    return f"I have a {name} car in {color} color worth RS-{price}"

print(car("BMW","Black","2cr"))
print("--"*20)

#2

def employee(name,company,position):
    return f"I am  {name} employee at {company} working as {position}"

print(car("raju","TCS","Developer"))
print("--"*20)

#3
def city(name,population):
    return f"We have {population} of population in {name}"
print(city(300000,"Nanded"))
print("--"*20)
print("--"*20)


#keyword args
#1
def room(size,no_windows):
    return f"The size of my room is {size},and windows count is {no_windows}"
print(room(size=10*10,no_windows=2))
print("--"*20)
#2
def course(subject,trainer):
    return f"I am learning {subject} under the guidence of {trainer}"
print(course(trainer="Mr.sagar",subject="Python"))
print("--"*20)
#3
def address(area,city):
    return f"Area={area}\ncity={city}"
print(address(area="Punjagutta",city="Hyderabad"))
print("--"*20)



#position only args
#1
def details(name,city,job,/,age):
    return f"name:-{name}\ncity:-{city}\njob:-{job}\nAge:-{age}"
print(details("faisal","nanded","developer",age="21"))
print("--"*20)
#2
def classroom(students,trainer,/,ac):
    return f"No.of students:-{students}\n Trainer:-{trainer}\n count of Air conditions is {ac}"
print(classroom(90," Md Rafik",ac=3))
print("--"*20)
#3
def bike(name,model,/,color,price):
    return f"Name:-{name}\nmodel:-{model}\ncolor:-{color}\nprice:-{price}"

print(bike("GT650",2024,color="gray",price="2lackh"))
print("--"*20)
print("--"*20)


#Keyword only args
#1
def hospital(name,department,*,no_doctors):
    return f"name :-{name}\n department :-{department}\n no of doctors :-{no_doctors}"
print(hospital("Apolo",["heart","lungs"],no_doctors=4))
print("--"*20)
#2
def shirt(color,*,price,brand):
    return f"I am wearing a short of {color} color.its price is around{price}-/.and it is of {brand} brand"
print(shirt("blue",price=900,brand="H&M"))
print("--"*20)
#3
def shoes(brand,*,type):
    return f"The shoes i have is {type} of {brand}"
print(shoes("nike",type="sneakers"))
print("--"*20)
print("--"*20)


#combination of position only and keyword only arguments
#1
def bank(ac_no,ac_holder,/,name,branch,city,*,dob,money):
    return f"account number={ac_no}\naccount holder name{ac_holder}\nname of the bank={name}\nBranch name={branch}\nCity={city}\n Date of birth={dob}\nAmount={money}"
print(bank(123455,"faisal","SBI","Hyderabad","hyderabad",dob="10 dec 2004",money=400000000))
print("--"*20)
#2
def hyderabad(police,malls,/,population,public_transport,*,areas,bridges):
    return f"In hyderabad there are {police} Police stations,There are {malls}Malls in city,population of the city is {population} for the we have {public_transport} Public Transportation,In huderabad There are {areas} Areas And {bridges} Bridges"
print(hyderabad(8,6,"40k",public_transport=4,areas=40,bridges=80))
print("--"*20)
#3

# variable length positional args

def sum(*args):
    a=0
    for i in args:
        a+=i
    print(a)

sum(10,292,3983,821,292)


#variable length keyword arguments

def funtion(**kwargs):
    a=0
    for i in kwargs.items():
        a+=i[1]

        print(i)
    print(a)
    print(kwargs)

funtion(a=10,b=20,c=38,d=40,e=95)
    
#combination of keyword length and position length args
# def webseries(**kwargs,*args):
#     print(kwargs,args)
# webseries(1,2,3,4,3,) 
#SyntaxError: arguments cannot follow var-keyword argument

def webseries(*args,**kwargs):
    print("positional args",args)
    print("Keyword arguments",kwargs)

webseries("squid games","Breaking Bad","Game of Thrones",action=["John wick","Family man","vikings"],theft=["money heist","Berlin"],horror=["kanchana","raj mahal","wednesday","Anabelle"],thriller=["Hit","War2"])

# position length arguments
#1
def cars(*args):
    print("Cars using position Length args",args)

cars("Bmw","supra","lexes","fortuner")

#2
def bikes(*args):
    print("bikes",args)

bikes("Gt650","benelly","z900")

#3
def subjects(*args):
    print("subjects",args)
subjects("python","Django","web tech")

# Keyword length arguments
#1
def cities(**kwargs):
    print("Cities",kwargs)

cities(telengana="Hyderebad",karnataka="Bengluru",Uttar_pradesh="delhi",maharashtra="mumbai",Maharashtra="pune")

#2
def numbers(**kwargs):
    print(" Random numbers",kwargs)
numbers(a=10,b=22,c=3,d=83,e=4,f=3)

#3
def movies(**kwargs):
    print("Movies with their lead roles\n",kwargs)
movies(kingdom="Vijay",Saiyaara="Ahaan",War_2="Hritik Roshan")