no=(int(input("enter the number:")))
for i in range(1,no+1):
    for j in range(1,no+1):
        if (i==1 or i+j==no+1 or i==no):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()