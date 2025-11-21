no=5
for i in range(1,no+1):
    for j in range(1,no+1):
        if(j==1 or
           i==1 and j!=no or
           i==no and j!=no or
           i==(no+1)//2 and j!=no 
           or j==no and i!=no and i!=1 and i!=(no+1)//2
           ):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()