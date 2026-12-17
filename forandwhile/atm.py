balance = 1000
cpin="1234"
for attempt in range(3):
    pin = input("Enter your PIN: ")

    if pin == cpin:
        print("PIN correct!")
        break
    else:
        print("Wrong PIN. Try again.")

else:
    print("Too many wrong attempts. Your account is locked.")
    exit()
       

while True:
    print(f"Balance: Rs. {balance}")
    choice = input("Choose 1-3 or exit")
    if choice == "1":
        balance += int(input("Deposit: "))
    elif choice == "2":
        amount = int(input("Withdraw: "))
        if amount > balance:
            print("Not enough money")
        else:
            balance -= amount
    elif choice == "3":
        print("Thank you! Bye")
        break