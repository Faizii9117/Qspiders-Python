no=5
for i in range(1,no+1):
    for j in range(1,no+1):
        if(i==1 and j!=no or
           j==1 or
           i==((no+1)//2) and j!=no
           ):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()