a=int(input("enter the value of the a:"))
b=int(input("enter the value of the b:"))
c=int(input("enter the value of the c:"))
if a>b and a>c:
    print("the largest number is :",a)
elif b>c:
    print("the largest number is :",b)
else:
    print("the largest number is :",c)