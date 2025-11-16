#calculator
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b

while True:
    num1=int(input("enter the first number:"))
    if num1=="quit":
        break
    operation=input("enter the operation(+,-,*,/):")
    if operation=="quit":
        break
    num2=int(input("enter sec no:"))
    if num2=="quit":
        break
    if operation=="+":
        result=add(float(num1),float(num2))
    elif operation=="-":
        result=subtract(float(num1),float(num2))
    elif operation=="*":
        result=multiply(float(num1),float(num2))
    elif operation=="/":
        result=division(float(num1),float(num2))
    print("the result is:",result)