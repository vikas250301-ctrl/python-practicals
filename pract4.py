a=int(input("Enter your first number:"))
b=int(input("Enter your second number:"))
c=int(input("Enter your third number:"))

if(a>b and a>c):
    print("A is largest")
elif(b>c and b>a):
    print("B is largest")
else:
    print("C is largest")
