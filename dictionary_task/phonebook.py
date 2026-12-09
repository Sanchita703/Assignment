contacts = {"Ram": "9801111111",
            "Sita": "9802222222"}
name = input("New contact name: ")
phone = input("Phone number: ")
contacts[name] = phone          # add it​
print("All contacts:", contacts)
print("Total:", len(contacts))

find = input("Search a name: ")

result = contacts.get(find, "Not found")

print("Number:", result)
remove =input("Enter name you want to remove:")
print(f"Remove:{remove}")
print(contacts.pop(remove,"Not in list"))

print(f"All contacts name:{contacts.keys()}")