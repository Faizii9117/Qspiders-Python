no=5
for i in range(1,no+1):
    for j in range(1,no+1):
        if(i==1 and j!=1 or
           j==no and i!=1 and i>(no+1)//2 and i!=no or
           i==no and j!=no or
           i==(no+1)//2 and j!=no and j!=1 or
           j==1 and i!=1 and i<(no+1)//2 
           ):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()