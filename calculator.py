N1 = float (input("Enter the first number :"))
N2 = float (input("Enter the second number :"))

print ("What calculation do you want to perform ?")
print("+ - * / % ^2")
choice = input("Choose :")

match choice :
    case "+":
        print(round(N1+N2,2))
    case "+":
            print(round(N1+N2,2))
    case "-":
            print(round(N1-N2,2))
    case "*":
            print(round(N1*N2,2))
    case "/":
            print(round(N1/N2,2))
    case "%":
            print(round(N1%N2,2))
    case "^2":
            print(round(N1**N2,2))
    case "-":
            print("Invalid Choice")
   