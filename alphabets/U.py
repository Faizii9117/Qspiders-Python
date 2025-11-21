no=5
for i in range(1,no+1):
    for j in range(1,no+1):
        if(j==1 and i!=no
           or j==no and i!=no
           or i==no and j!=1 and j!=no
           ):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()