# function to find given number is prime or not
def count_1(no):
    count=0
    for i in range(1,no+1):
        if(no%i==0):
            count+=1
    return count
num=int(input("enter the number"))
res=(count_1(num))
print(res)
if(res==2):
    print("prime number")
else:
    print("not a prime number")


#define a python function to return sum of the digits of the given number
def sum(no):
    sum=0
    while no>0:
        rem=no%10
        sum=sum+rem
        no=no//10
    return sum

num=int(input("Enter the number :"))
res=sum(num)
print(res)

# wapf to print a prime palindrome

# define a python function to find factorial of each digit in the given number
