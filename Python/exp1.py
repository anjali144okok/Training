try:
  a = int(input("Enter a number: "))
  b = int(input("Enter another number: "))
  print(a/b)
except ZeroDivisionError:
    print("Denominator cannot be zero")
except ValueError:
    print("enter int only") 
except Exception:
    print("Contact to admin")
else:
    print("There is no exception")
finally:
    print("completed")    
