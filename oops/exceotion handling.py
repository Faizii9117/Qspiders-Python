'''1) An exception is an unauthorized event which will occur while execution of 
the program and which will stop the flow of execution. 
2) Exceptions which occur which terminates the program.
we have three types of exceptions
1. specific exception handling
2. generic exception handling
3. defaulf exception handling

Note*- Except syntax error all errors are considered as exceptions
In python to handle with exceptions mainly we have two blocks i.e try and except

1.Try. it is used to write the complete code which raises an exception
2.Except. it is used to return a solution for the error

SPECIFIC EXCEPTION HANDLING
It is a type of exception handling where we use only if we know the type of error
for a single try block we can have multiple except block

EXCEPTION
syntax:-
try:
    program
except errorname:
    error

'''
def specific():
    try:
        a=int(input("enter the number"))
        b=int(input("enter the second number"))

        return a/b
    except ValueError:
        return"user must enter only integer numbers"
    except ZeroDivisionError:
        return"second number must be non-zero"

# print(specific())

''' 
GENERIC EXCEPTION HANDLING
    In case of generic exception handling whenever we dont know what type of 
exception is our program returning scince we dont know the name of the error 
instead of error name in except block we write exception this exception holds
the error which the program is giving 
SYNTAX:-
try:
    program
except exception:
    solution
'''

def generic():
    try:
        a=int(input("enter the number"))
        b=int(input("enter the second number"))

        print(a/b)
    except Exception as a:
        print(a)

# generic()
# division by zero
# invalid literal for int() with base 10: 's'
# invalid literal for int() with base 10: ''

'''
DEFAULT EXCEPTION:
It hhandles all kind of errors .
The problem in generic exception is, exception in except block will not return 
the desired output
SYNTAX:-
    Try:
        code
    except:
        exception


'''
try :
    a=int(input("enter the number"))
except:
    print("please enter only valid number")
finally:
    print("program executed succesfully")


'''
CUSTOM EXCEPTION
In python user can raise there own customized errors based on the requirements
but they should folow some syntax
SYNTAX:-
raise Errorname("msg")
''' 
a=int(input("enter the number:-"))
# if a>10:
#         ...
# else:
#     raise ValueError("a must be greater then 10")


try:
    if a>10:
        ...
    else:
        raise ValueError("a must be greater then 10")
except Exception as e:
    print(e)

class Incorect(Exception):
    ...
class ATM:
    def __init__(self,account_number,name,pin,balance):
        self.account_number=account_number
        self.name=name
        self.pin=pin
        self.bal=balance
    def check_bal(self,acc,pin):
        if self.account_number==acc:
            if self.pin==pin:
                print(f"Your bank balance is{self.bal}")
            else:
                raise Incorect("you have entered the wrong pin")
        else:
            raise Incorect("Account number doesn't match")
        
obj=ATM(12345,"raju",786,20000)
obj.check_bal(12345,786)