a = float(input("Введи число a: "))
b = float(input("Введи число b: "))
c = input("Введи дію (+, -, *, /): ")
if c == "+":
    print(a + b)
elif c == "-":
    print(a - b)
elif c == "*":
    print(a * b)
elif c == "/":
    if b == 0:
        print("Ділення на нуль")
    else:
        print(a / b)
