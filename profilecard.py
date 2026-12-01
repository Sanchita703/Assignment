Name = input ("Enter your Full Name :").strip().title()
BirthYear = int (input ("Enter your English Birth Year :"))

Age = 2026 - BirthYear
Check = len(Name) > 10

print(f"Full Name : {Name.upper()}")
print(f"Age : {Age}")
print(f"Name is longer than 10 characters : {Check}")