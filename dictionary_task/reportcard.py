name = input("Student name: ")
m = int(input("Maths: "))
s = int(input("Science: "))
e = int(input("English: "))

marks = {"Maths": m, "Science": s,

         "Etenglish": e}

report = {"name": name, "marks": marks}
total =sum(marks.values())
print("===== REPORT CARD =====")
print("Name :", report["name"])
print("Marks:", report["marks"])
print(f"Total Marks:{total}")
print(f"Average Marks:{round(total /len(marks),1)}")
print(f"Best Marks:{max(marks.values())}")