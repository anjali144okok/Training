'''n=int(input("Enter value of n "))
for row in range(1, n+1):
    for col in range(1, n+1):
        if col>row and col<=n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''


'''n= int(input("Enter value of n "))
for row in range(1, n+1):
    for col in range(1, 2*n):
        if col>=n - row +1 and col<= n + row -1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''

'''n= int(input("Enter value of n "))
for row in range(1, n+1):
    for col in range(1, n+1):
        if row==1 or row==n or col==n-row+1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''

'''n= int(input("Enter value of n "))
for row in range(1, n+1):
    for col in range(1, 2*n):
          if row!=1 and col>=n-row+2 and col<= n+row-2:
            print(" ", end=" ")
          else:
            print("*", end=" ")
    print()'''

n= int(input("Enter value of n "))

for row in range(1, n+1):
    for col in range(1, 2*n):
        if   col>=n-row+2 and col<= n+row-2: 
            print(" ", end=" ")
        else:
            print("*", end=" ")
    print()

for row in range(n-1, 0, -1):
    for col in range(1, 2*n):
        if row!=n and col>=n-row+2 and col<= n+row-2: 
            print(" ", end=" ")
        else:
            print("*", end=" ")
    print()    
