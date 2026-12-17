def deposit(balance, amount):
    return balance + amount

def withdraw(balance, amount):
    if amount > balance:
        print("Not enough money")
        return balance
    return balance - amount
# balance = deposit(balance, 500)
# print(balance)     
# balance = withdraw(balance, 2000)
# print(balance)

def show_menu():
    print("\n===== ATM MENU =====")
    print("1. Add (Deposit)")
    print("2. Take (Withdraw)")
    print("3. Exit")

def check_pin(pin):
    return pin == "1234"

pin = input("Enter your PIN: ")

if check_pin(pin):
    print("PIN correct!")
    balance = 1000
    while True:
        print(f"Balance: Rs. {balance}")
        show_menu()
        choice = input("1 Add 2 Take 3 Exit: ")
        if choice == "3":
            print("Thank you! Bye")
            break
        if choice == "1":
            amount = int(input("Amount: "))
            balance = deposit(balance, amount)
        elif choice == "2":
            amount = int(input("Amount: "))
            balance = withdraw(balance, amount)
        else:
            print("Choose 1 to 3")
else:
    print("Incorrect PIN!")