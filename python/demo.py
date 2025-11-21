

# wapp to find factorial of digit of a given number.
# no=145
# sum=0
# while no>0:
# 	rem=no%10
# 	fact=1
# 	for i in range (1,rem+1):
# 		fact=fact*i
# 	sum=sum +fact
# 	no=no//10
# print(sum)

  
# wapp to check wether the given number is amagstrom number or not
num = 153
temp = num
num_digits = len(str(num))
sum = 0

while num > 0:
    rem = num % 10
    sum += rem ** num_digits
    num = num // 10


if sum == temp:
    print(temp, "is an Armstrong number")
else:
    print(temp, "is not an Armstrong number")
