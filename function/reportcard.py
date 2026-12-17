def get_grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 40:
        return "C"
    return "F"

marks = {"Ram": 78, "Sita": 92, "Hari": 35}

for name, mark in marks.items():
    grade = get_grade(mark)
    print(f"{name}: {mark} -> {grade}")

av = sum(marks.values())/len(marks)
print(f"Class average marks:{av}")