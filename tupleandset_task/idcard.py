name = input("Name: ")

age = input("Age: ")

city = input("City: ")

card = (name, age, city)    

n, a, c = card              


print("====== ID CARD ======")

print(f"Name : {n}")

print(f"Age  : {a}")

print(f"City : {c}")


marks = (70, 85, 90)

print(max(marks))
print(min(marks))
print(sum(marks))

F = list(card)

F[2]= "Pokhara"
C = tuple(F)
print(f"Data:{F}")