Customer_Name = input ("Customer Name :")
item = input ("Item name :")
price = float (input ("Price Rs."))
quantity = int (input ("Quantity :"))

VAT =  price * 13 / 100
total = price * quantity + VAT *quantity


print ("----- BILL -----")
print (f"Customer Name : {Customer_Name}")
print (f"Item : {item}")
print (f"Original Price : Rs.{price}")
print (f"Total Price : Rs.{price}*{quantity} + Rs.{VAT} * {quantity} = Rs.{total}")
