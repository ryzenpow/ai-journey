todos = ["go to the gym", "buy groceries", "pay bills"]


print("To-Do list:")
for number, todo in enumerate(todos, start=1):
    print(f"{number}. {todo}")

add_todo = input("Add another to-do? (y): ").lower()
if add_todo == "y":
    new_todo = input("To-do: ")
    todos.append(new_todo)
    print("Added!")


for number, todo in enumerate(todos, start=1):
    print(f"{number}. {todo}")

remove_todo = input("Do you want to remove? (y): ")
if remove_todo == "y":
    done = int(input("Which number is done? "))
    todos.pop(done - 1)
    print("Removed!")

for number, todo in enumerate(todos, start=1):
    print(f"{number}. {todo}")

print(f"Tasks left: {len(todos)}")
print("Remember to do your tasks!")
