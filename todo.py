tasks = []

tasks.append(input("Task 1: "))
tasks.append(input("Task 2: "))
tasks.append(input("Task 3: "))

print(tasks)
print(f"You have {len(tasks)} tasks.")

number = int(input("Done with task number: "))
done = tasks.pop(number - 1)

print("Completed task:", done)
print("Remaining tasks:", tasks)
