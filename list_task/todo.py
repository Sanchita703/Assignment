tasks = []

tasks.append(input("Task 1: "))
tasks.append(input("Task 2: "))
tasks.append(input("Task 3: "))

print(tasks)
print(f"You have {len(tasks)} tasks.")
print(f"First task: {tasks[0]}")
print(f"Second task: {tasks[1]}")
print(f"Third task: {tasks[2]}")

number = int(input("Done with task number: "))
done = tasks.pop(number -1)

print(f"Completed task:{done}")
print(f"Remaining tasks:{tasks}")
