def has_number(password):
    for letter in password:
        if letter in "0123456789":
            return True
    return False

def capital(password):
    for letter in password:
        if letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            return True
        return False

    
def is_strong(password):
    long_enough = len(password) >= 8
    return long_enough and has_number(password)

while True:
    password = input("New password: ")

    if is_strong(password):
        print("Strong password. Saved!")
        break
    print("Use 8 or more number,character or capital letter.")