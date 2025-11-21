#1. wapp to check whether the number is negative. if negative print negative.
num = int(input("enter the number"))
if num < 0:
	print("number is negative")
	 
print("Thank you !!")


#2. wapp to check whether a number is even or not. if even,add 1 and make odd.
num= int(input("enter the number"))
if num%2==0:
	print("number is even")
	odd=num+1
	print("num is now converted to odd",odd)
	
	
	
#3. wapp to check whether the number is positive.
num = int(input("enter the number"))
if num > 0:
	print("number is positive")
	 
print("Thank you !!")


#4. wapp to check whether a number is even or odd.
num=int(input("enter the number"))
if num%2==0:
	print("even")
else:print("odd")

#5. wapp that checks if a given number is divisible by 5.
num=int(input("enter the number :"))
if num%5==0:
	print("number is divisible of 5")
else: print("number is not divisible by 5")


#6. wapp to check if a user-input age is eligible for voting (18+).
age=int(input("enter the age"))
if age>=18 :
	print("you are eligible for vote")
else:
	print("you are not eligible for vote")
	
	
#7. wapp to check if a given string is "hello".
str="hello"
if str=="helo":
	print("yes")
else:
	print("no")
	
	
#8. wapp to check whether the number is positive or negative.
num=int(input("enter the number"))
if num>0:
	print(" number is+ve")
else:print("number is-ve")


#9. wapp to find maximum of two numbers.


#10. wapp that categories a person's age into child (0-12), teenager (13-19), adult (20-64),or senior (65+).
age=int(input("enter the age :"))
if age>0 and age<12:
	print("child")
elif age>13 and age<19:
	print("teenager")
elif age>20 and age<64:
	print("adult")
elif age>65:
	print("senior citizen")
else:("invalid input !!")
#11. wpp buil a calculator that performs addition, subtraction, multiplication, or division based o user input.
num=int(input("enter 1 for add :"))
num=int(input("enter 2 for sub :"))
num=int(input("enter 3 for mul :"))
num=int(input("enter 4 for div :"))

if num==1:
	

#12. wapp to check if a character is a vovel or consonent or digit.
 vovel=['a','e','i','o','u']
 consonent=['b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z']
 i=input("enter something:")
if i in vovel:
	print("input is a vovel:")
elif i in  consonent:
	print("input is consonent:")
else:print('digit')



#13. wapp to check if a number is a positive, negative ,or zero. if positive ,check if its even or add.
num=int(input("enter the number"))
if num>0:
	print(" number is+ve")
if num%2==0:
	print("number is even")
elif num%2==1 :
	print("number is odd")
else: 
    print("number is-ve")




#14. wapp to check the given number is prime number or not.?
num=int(input("enter the number:"))
count=0
for i in range (1,num+1):
	if num%i==0:
		count=count+1
if count==2:
	print("Entered number is a prime ",num)
else:
	print("number is not prime")
	
#15. wapp to print factors of the given number.?
num=int(input("enter the number:"))
count=0
for i in range (1,num+1):
	if num%i==0:
		print("The factorial of ",num ,"is",i)
		
#16. wapp to print  sum of all factors of the given number.?
num=int(input("enter the number:"))
count=0
for i in range (1,num+1):
	if num%i==0:
		print("The factorial of ",num ,"is",i)
		count=count+i
		
print("sum of the factorial is",count)


#17. wapp to check the given number is perfect number or not.?
num=int(input("enter the number:"))
count=0
for i in range (1,num):
	if num%i==0:
		count=count+i
		print("The factorial of ",num ,"is",i)
print("sum of the factorial is",count)
if count == num:
	print("the number is a perfect number")
else:
	print("the number is not perfect")
		
		
#18.write a python program to print only even number in the given number
no=123456789
while no !=0:
	rem=no%10
	if(rem%2==0):
		print(rem,"even")
	else:
		print(rem,"odd")
	no=no//10   
#19.write a python program to print only odd number in the given number
num=1891809182
num=2

#20.write a python program to print even and  odd number in the given number		
    

		