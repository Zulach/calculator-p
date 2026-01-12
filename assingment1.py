a=float(input("input a:" ))
b=float(input("input b:" ))

meth=input("Input method: ")


if meth=="+":
 print(a+b)

elif meth=="-":
 print(a-b)

elif meth=="*":
 print(a*b)

elif meth=="/":
 if b!=0:
  print(a/b)

 else: 
    print("invalid")

