# 1.Finding factorial
# The factorial of a number (written as n!, pronounced “n factorial”) 
# is the product of all positive integers from 1 up to that number.
# 3!=3×2×1=6
# 5!=5×4×3×2×1=120
# no=5
# count=1
# for i in range(1,no+1):
#     count=count*i
# print(count)

# def fact(no):
#     count=1
#     for i in range(1,no+1):
#         count=count*i
#     return count

# print(fact(6))

# 2. sum of the number
# no=12345
# sum=0
# while no>0:
#     rem=no%10
#     sum=sum+rem
#     no=no//10
# print(sum)

# def sum(no):
#     sum=0
#     while no>0:
#         rem=no%10
#         sum=sum+rem
#         no=no//10
#     return sum

# print(sum(12345))

# 3.composite number
# for i in range(1,101):
#     count=0
#     num=i
#     for k in range (1,num+1):
#         if i%k==0:
#             count+=1
#     if count!=2:
#         print(i,"is a composite number")
#     else:
#         print(i,"it is not a composite number")

# 4.checking prime number
# print("Program for prime number")
# no=int(input("Enter the number"))
# count=0
# for i in range(1,no+1):
#     if (no%i==0):
#         count+=1
# if count==2:
#     print(no,"is a prime number")
# else:
#     print(no,"is not a prime number")

# 5.Generating fibonacci Series

# 6.Armstrong Numbers
# num=int(input("Enter the number"))
# temp=num
# digit=len(str(num))
# sum=0
# while num>0:
#     rem=num%10
#     sum=sum+rem**digit
#     num=num//10
# if sum==temp:
#     print(temp,"is an armstrong number")
# else:
#     print(temp,"is not a armstrong number")

# 7.Palindrome NUmber
# for i in range(1,1001):
#     num=i
#     rev=0
#     while i>0:
#         rem=i%10
#         rev=rev*10+rem
#         i=i//10
#     if num==rev:
#         print(num,"is the palindrome number")
# 8.Perfect number
# for i in range (1,1000):
#     sum=0
#     for f in range(1,i):
#         if i%f==0:
#             sum+=f
        
#     if sum==i:
#         print(i,"is the perfect number")
# 9.Strong number

# 10.leap year
# year=int(input("Enter the year"))
# if year %4==0 and(year%100!=0 or year%400==0):
#     print(year,"is a leap year")
# else:
#     print(year,"is not a leap year")


# 11.Automorphic number

# 12.check Spy number
# no=int(input("Enter the number"))
# sum=0
# mult=1
# num=no
# while no>0:
#     rem=no%10
#     sum=sum+rem
#     mult=mult*rem
#     no=no//10
# if sum==mult:
#     print(num,"is the spy number")
# else:
#     print(num,"is not a spy number")

# 13.check Neon number
# 14.Check Harshad number
# 15.Magic Number
# 16.Abundant number
# 17.xylem number  
# 18.pholem number
# 19.prime palindrome 


