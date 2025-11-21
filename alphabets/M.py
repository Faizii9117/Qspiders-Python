no=5
for i in range(1,no+1):
    for j in range(1,no+1):
        if (j==1 or j==no or(i==j and i<=(no+1)//2) or i+j==(no+1) and i<=j):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()