no=5
for i in range(1,no+1):
    for j in range(1,no+1):
        if(i==1 or i==no or j==(no+1)//2
           ):
            print("*",end=" ")
        else:
            print(" ", end=" ")
    print()