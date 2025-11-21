no=(int(input("enter the number:")))
for i in range(1,no+1):
    for j in range(1,no+1):
        if (i==j or i+j==no+1):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()