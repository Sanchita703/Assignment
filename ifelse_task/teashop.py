menu = {"tea": 20, "coffee": 50, "momo": 150}
print("Menu:", menu)

item = input("Your order: ").strip().lower()

 
if item in menu:
    qty = int(input("How many? "))
    total = menu[item] * qty
    print(f"Total: Rs. {total}")

    if total >= 500:
        discount=total*0.1
        total=total-discount
        print(f"Your total was more than Rs.500 so you get 10% off and now your total price is{total}")

    elif total >= 200:
        discount = total * 0.05
        total = total - discount
        print(f"Your total was more than Rs.200 so you get 5% off and now your total price is{total}")

    else:
        discount = 0
        final_bill = total
        print("No discount")
else:
    print("Sorry, we don't have that")