'''def add2(a,b=12):
    return a*b
#keyword arguments
#call
add1(12,23)
add2(12) or add2(12,34)
add2(b=12,a=23)
print()
# Arbitrary no of  arguments
def add(*args):
    print(args)
add(12,23,34)'''
# write a function which can return the sum of any no of value.
def my_sum(*args):
    sum=0
    for i in args:
        sum=sum+i
    return sum
print(my_sum(12,23,34,45,56,67,78,89))  