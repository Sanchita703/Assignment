cart = [
    ["Bread", 60 ,2],
    ["Milk", 120 ,1],
    ["Eggs", 15 ,12],
]

name, price, quantity = cart[0]
bread = price * quantity
print(f"{name}:Rs.{bread}")

name, price, quantity = cart[1]
milk = price * quantity
print(f"{name}:Rs.{milk}")

name, price, quantity = cart[2]
eggs = price * quantity
print(f"{name}:Rs.{eggs}")

Total = bread + milk +eggs
print(f"Your Total Bill is:{Total}")