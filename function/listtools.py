def remove_duplicates(items):
    return sorted(set(items))

def total_price(cart):
    total = 0
    for price in cart.values():
        total += price
    return total

names = ["Ram", "Sita", "Ram", "Hari", "Sita"]
print(remove_duplicates(names))

cart = {"rice": 1200, "oil": 350, "sugar": 140}
print(total_price(cart))