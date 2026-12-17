from shoptool import subtotal,add_vat,discount

momo = subtotal(150, 2)
priceafterdiscount= discount(momo,15)
total = add_vat(priceafterdiscount)

print(f"Momo: Rs. {momo}")
print(f"Price after discount :Rs. {priceafterdiscount}")
print(f"With VAT: Rs. {total}")