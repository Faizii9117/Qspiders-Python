# program to print natural numbers using recursion
# def natural(n):
#     if n<=10:
#         res=n*5
#         print('5 * ',n,'=',res)
#         natural(n+1)
# natural(1)

# def natural(n):
#     if 1<=n:
#         print(n)
#         natural(n+1)

# natural(20)

#waprf to print odd numbers from 1 to 120.
# def odd(n):
#     if n<=120:
#         if n%2==1:
#             print(n)
#         odd(n+1)

# odd(1)

#DAPRF TO PRINT EVEN NUMBERS FROM  1 TO 120

# def even(n):
#     if n<=120:
#         if n%2==0:
#             print(n)
#         even(n+1)

# even(1)

def table(n,t):
    if n<=10:
        tab=n*t
        print(t,'*',n,'=',tab)
        # print(n)
        table(n+1,t)
num = int(input("Enter the number of table you want"))
table(1,num)

        