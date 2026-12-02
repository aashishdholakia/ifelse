a=int(input("enter your a value :"))
b=int(input("enter your b value :"))
c=int(input("enter your c value :"))

if a>=b and b>=c:
    print(" a is large ")
elif b>=a and b>=c:
    print("b is large") 
else:
    print("c is large")    