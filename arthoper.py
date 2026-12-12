a=int(input("enter the value of a:"))
b=int(input("enter the value of b:"))
choice=input("enter the choice of operator (+,-,*,/,//,%,**):")
if choice=='+':
    c=a+b
    print("the sum of the given numbers is :",c)
elif choice=='-':
     c=a-b
     print("the difference of the given numbers is :",c)
elif choice=='*':
     c=a*b
     print("the product of the given numbers is :",c)
elif choice=='/':
        c=a/b
        print("the division of the given numbers is :",c)
elif choice=='//':
        c=a//b
        print("the floor division of the given numbers is :",c)
elif choice=='%':
        c=a%b
        print("the modulus of the given numbers is :",c)
elif choice=='**':
        c=a**b
        print("the power of the given numbers is :",c)
else:
    print("invalid operator")