def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Can't divide by 0"
    return a / b

# print(add(10, 5))       
# print(divide(10, 0)) 

while True:
    op = input("Choose + - * / (q to quit): ")
    if op == "q":
        break
    x = float(input("First number: "))
    y = float(input("Second number: "))
    match op:
        case "+":
            print(add(x, y))
        case "-":
            print(subtract(x, y))
        case "*":
            print(multiply(x, y))
        case "/":
            print(divide(x, y))
        case _:
            print("Unknown sign")


