import math
def calculator():
    print("===CALCULATOR===")
    print("Opertions: +,-,*,/,%,**,sqrt,exit")
    while True:
        op = input("Enter operation: ").strip()
        if op == 'exit':
            print("Existing Calculator...")
            break
        if op == 'sqrt':
            num = float(input("Enter nuber: "))
            print("Result:",math.sqrt(num))
            continue
        num1 = float(input("Enter first number:"))
        num2 = float(input("Enter second number:"))
        if op =="+":
            print("Result:",num1+num2)
        elif op =="-":
            print("Result:",num1-num2)
        elif op == "*":
            print("Result:",num1*num2)
        elif op == "/":
            if num2 == 0:
                print("Error:Division by zero!")
            else:
                print("Result:",num1 / num2)
        elif op == "%":
            print("Result:",num1 % num2)
        elif op =="**":
            print("Result:",num1 ** num2)
        else:
            print("Invalid operation!")
calculator()
