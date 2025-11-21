no = int(input("Enter the number: "))
for i in range(1, no + 1):  
    for j in range(1, i + 1):
        if j == 1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    for j in range(2 * (no - i)):
        print(" ", end=" ")
    for j in range(1, i + 1):
        if j == 1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
for i in range(no, 0, -1):  
    for j in range(1, i + 1):
        if j == 1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    for j in range(2 * (no - i)):
        print(" ", end=" ")
    for j in range(1, i + 1):
        if j == 1 or j == i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


# no=int(input("Enter the number:"))
# no=5
# for i in range (1,no+1):
#     for j in range (1,no+1):
#         if(i+j==no+1 or 
#            i==1 or 
#            i==no):
#             print("* ",end=" ")
#         else:
#             print("  ",end=" ")
#     print()