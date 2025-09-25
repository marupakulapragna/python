#calculator
num1 = float(input("enter first number :"))
operation = input("enter (+,-,*,/) :")
num2 = float(input("enter second number:"))

#use of conditional statements
if operation == "+":
    result = num1+num2
elif operation == "-":
    result = num1-num2
elif operation == "*":
    result = num1*num2
elif operation == "/":
    result = num1/num2
else:
    result = "invalid operation"