prices = {"tea": 20, "coffee": 50,
 "samosa": 25}
prices["momo"] = 150            # new item​
print("Menu:", prices)

item = input("What do you want? ")
qty = int(input("How many? "))

price = prices.get(item, 0)

print(f"Price of one: Rs.{price}" )

print(f"Total bill: Rs.{price * qty}" )

print(f"Cheapest Iteam in the Menu:{min(prices.values())}")
print(f"Expensive Iteam in the Menu:{max(prices.values())}")
print(f"Sorted List:{sorted(prices)}")