def c_to_f(c):
    return c * 9 / 5 + 32

def f_to_c(f):
    return (f - 32) * 5 / 9
print(c_to_f(100))   
print(f_to_c(50))    

temp = float(input("Temperature in C: "))
print(f"That is {c_to_f(temp)} F")