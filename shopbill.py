item = input ("Item name :")
price = float (input ("Price Rs."))
quantity = int (input ("Quantity :"))

subtotal = price * quantity
total = subtotal *1.13

print ("----- BILL -----")
print (f"{item}={quantity} x Rs.{price} x 1.13(VAT) ")
print (f"Total: Rs.{total:}")
