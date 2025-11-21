no=5
for i in range(1,no+1):
    for j in range(1,no+1):
        if(j==1 and i!=1 and i!=no or
           i==1 and j!=1 and j!=no or
           j==no and i!=1 and i!=no or 
           i==no and j!=no and j!=1
           ):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()