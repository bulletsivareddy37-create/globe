a=int(input())
for i in range(1,a+1):
    for j in range(1,a-i+1):
        print(" ",end="")
    for j in range(1,2*i):
        print("*",end="")
    for j in range(0,2*(a-i)+1):
        print(" ",end="")
    for j in range(1,2*i):
        print("*",end="")
    print()
print(" "*((a-1)//2),end="")
for i in range(1,3*a+1):
    print("*",end="")
print()
for i in range(1,a+1):
    for j in range(1,i):
        print(" ",end="")
    for j in range(1,2*(a-i)+2):
        print("*",end="")
    for j in range(1,2*i):
        print(" ",end="")
    for j in range(1,2*(a-i)+2):
        print("*",end="")
    print()


