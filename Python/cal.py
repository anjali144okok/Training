def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b
while True:
    print("*"*30)
    print("Welcome to my Calculator".center(30))
    print("Select an option\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n")
    choice = int(input())
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if choice==1:
        print(f"Sum of {num1} and {num2} is: {add(num1,num2)}")
        
    elif choice==2:
        print(f"Difference of {num1} and {num2} is: {subtract(num1,num2)}")
        
    elif choice==3:
        print(f"Product of {num1} and {num2} is: {multiply(num1,num2)}")
    
    elif choice==4:
        print(f"Quotient of {num1} and {num2} is: {divide(num1,num2)}")
        
    else :
        print("Wrong choice")
    x=input("Do you want to exit press 0: ")
    if x==0:
        break    
           
      

