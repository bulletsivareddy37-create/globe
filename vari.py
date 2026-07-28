n=int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n):
            print("*",end="")
        else:
            print(" ",end="")
    print()

for i in range(1,n+1):
    for j in range(1,n+1):
        if(j==1 or i==j or i==n):
            print("*",end="")
        else:
            print(" ",end="")
    print()
for i in range(1,n+1):
    for j in range(1,n+1):
        if(j==n or i+j==n+1 or i==n):
            print("*",end="")
        else:
            print(" ",end="")
    print()
for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or j==1 or i==n or j==n):
            print("*",end=" ")
        else:
            print("  ",end="")
    print()
for i in range(1,n+1):
    for j in (1,n-i+1):
        print(" ",end="")
    for j in range(0,1):
        print("*",end="")
    for j in range(1,2*(i-2)):
        print(" ",end="")
    for j in range(1,i):
        print("*",end="")
    print()




