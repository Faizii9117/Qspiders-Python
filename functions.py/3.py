

# # # # dapf to return a factorial of a given number
# # # def fact(no):
# # #     count=1
# # #     for i in range (1,no+1):
# # #         count=count*i
# # #     return (count)

# # # num=int(input("Enter The num"))
# # # res=fact(num)
# # # print(res)
    
# # # # dapf to check the given number is strong number or not 
# # # def strong_num(n):
# # #     sum=0
# # #     num=n





# # def sum_count(no,count=0,sum=0):
# #     while no>0:
# #         rem=no%10
# #         count=count+1
# #         sum+=rem
# #         no=no//10
# #     return count,sum

# # countofdigit,sumofdigit=sum_count(12345)
# # print(countofdigit)
# # print(sumofdigit)


# # #define a python function to find the sum of even and odd numbers from 1 to 100

# def even_odd():
#     for i in range (1,2,101):
#         print(i)
    
# even_odd()


def palindrome(num):
    original=num
    reverse=0

    while num>0:
        digit=num%10
        reverse=reverse *10 + digit 
        num=num//10
    return original==reverse

n=int(input("Enter the number"))
if palindrome(n):
    print(n,"is the palindrome number")
else:
    print(n,"is not a palindrome number")