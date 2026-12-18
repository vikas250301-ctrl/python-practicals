a=int(input("Enter first sub marks:"))
b=int(input("Enter second sub marks:"))
c=int(input("Enter third sub marks:"))
d=int(input("Enter fourth sub marks:"))
e=int(input("Enter fifth sub marks:"))
total=a+b+c+d+e
per=(total/500)*100

if(per>90):
   print("A Grade",per)
elif(per>80):
    print("B Grade",per)
elif(per>70):
    print("C Grade",per)
else:
    print("D grade",per)
