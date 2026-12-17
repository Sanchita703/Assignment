def subtotal(price, qty):
    return price * qty

def add_vat(amount):
    return amount + amount * 13 / 100

def discount(amount,percent=10):
    return amount- amount*percent/100