no=(int(input("enter the number:")))
for i in range(1,no+1):
    for j in range(1,no+1):
        if (i==1 and j!=1 and j!=no
            or j==1 and i!=1
            or j==no and i!=1
            or i==(no+1)//2):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()