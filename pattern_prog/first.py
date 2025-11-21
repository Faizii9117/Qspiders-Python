 
# #no=int(input("enter the number:"))
# no=5
# for i in range (1,no+1):
#     for j in range(1,no+1):
#         print(j%2,end=" ")
#     print()


# no=int(input("enter the number:"))
# for i in range(1,no+1): #row
#     for j in range (1,no+1): #col
#         if(i+j<=no+1):
#             print(j,end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# no=int(input("enter the number:"))
# for i in range(1,no+1): #row
#     for j in range (1,no+1): #col
#         if(i+j<=no+1):
#             print(j%2,end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# no=int(input("enter the number:"))
# for i in range(1,no+1): #row
#     for j in range (1,no+1): #col
#         if(i>=j):
#             print("*",end=" ")
#         elif(i<=j):
#             print("@",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# no=int(input("enter the number:"))
# a='A'
# for i in range(1,no+1): #row
#     for j in range (1,no+1): #col
#         if(j==1 or i==no or i==j):
#             print("#",end=" ")
#         elif(i>=j):
#             print(a,end=" ")
#             a=chr(ord(a)+1)
#         else:
#             print(" ",end=" ")

#     print()

# no=int(input("enter the number:"))
# for i in range(1,no+1): #row
#     for j in range (1,no+1): #col
#         if(i==no or i==j and i>=(no + 1)//2) or (i+j==(no+1) and j<=(no+1)//2):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")

#     print()

# no=int(input("enter the number:"))
# for i in range(1,no+1): #row
#     for j in range (1,no+1): #col
#         if(j==(no+1)//2 or i==(no+1)//2 or i==no or
#          i+j==no+1 and j<=(no+1)//2 or
#          i==j and j>=(no+1)//2):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")

#     print()





# no=10
# for i in range(no+1):
#     for j in range(no+1):
#         if(j==no or
#         j==(no+1)//2 or
#         i==(no+1)//2 or
#         i==j and i>=(no+1)//2 or
#         i+j==no+1 and i<=(no+1)//2
#         ):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()




# no=10
# for i in range(no+1):
#     for j in range(no+1):
#         if(i==1 or
#         j==(no+1)//2 or
#         i==(no+1)//2 or
#         i+j==(no+1) and i<(no+1)//2 or
#         i==j and i<(no+1)//2):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# no=int(input("Enter the Number : "))
# for i in range(1,no+1):
#     for j in range(1,no+1):
#         if(j==(no+1)//2 or
#         i==(no+1)//2 or
#         j==1 or
#         i==j and i<=(no+1)//2 or
#         i+j==(no+1) and i>=(no+1)//2):

#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

no=10
for i in range(1,no+1):
    for j in range(1,no+1):
        if(i==1  or
        i==no and j!=1 and j!=no or
        j==(no+1)//2 and i<(no+1)//2 or
        i==(no+1)//2 and j!=1 and j!=no or
        j==1 and i!=no and i>(no+1)//2 or
        j==no and i!=no and i>(no+1)//2):

            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


