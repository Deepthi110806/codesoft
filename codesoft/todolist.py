tasks = []

def show_tasks():
    if not tasks:
        print("No tasks available")
    else:
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}")

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print("Task added!")

def update_task():
    show_tasks()
    num = int(input("Enter task number to update: ")) - 1
    if 0 <= num < len(tasks):
        tasks[num] = input("Enter new task: ")
        print("Task updated!")
    else:
        print("Invalid task number")

def delete_task():
    show_tasks()
    num = int(input("Enter task number to delete: ")) - 1
    if 0 <= num < len(tasks):
        tasks.pop(num)
        print("Task deleted!")
    else:
        print("Invalid task number")

while True:
    print("\n1.Add\n2.View\n3.Update\n4.Delete\n5.Exit")
    choice = input("Choose: ")

    if choice == '1':
        add_task()
    elif choice == '2':
        show_tasks()
    elif choice == '3':
        update_task()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        break
    else:
        print("Invalid choice")
