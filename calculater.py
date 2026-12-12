# calculator
a = float(input("enter first number: "))
b = float(input("enter second number: "))
print(" addition, Subtraction ,  Division,  Multiplicatio")
op = input("enter your choice (+,*,/,-): ")

if op == '+':
    print(a + b)
elif op == '-':
    print(a-b)
elif op == '/':
    if b == 0:
        print("cannot divide by zero")
    else:
        print(a / b)
elif op == '*':
    print(a*b)
else:
    print("invalid choice")