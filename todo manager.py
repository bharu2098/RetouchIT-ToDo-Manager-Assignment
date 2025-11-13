# To-Do List Manager

tasks = []  

def show_menu():
    print("\n--- To-Do List Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

def add_task():
    task = input("Enter the task: ")
    tasks.append(task)
    print(f" Task '{task}' added successfully!")

def view_tasks():
    if not tasks:
        print(" No tasks yet! Add one.")
    else:
        print("\n Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

# Main loop
while True:
    show_menu()
    choice = input("Choose an option (1-3): ")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        print(" Exiting To-Do List Manager. Goodbye!")
        break
    else:
        print(" Invalid choice. Please try again.")
