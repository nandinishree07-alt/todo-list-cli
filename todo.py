tasks = []

def show_menu():
    print("\n====== TO-DO LIST MENU ======")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")


while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        if len(tasks) == 0:
            print("\n📌 No tasks available.")

        else:
            print("\n📋 Your Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    elif choice == "2":
        task = input("Enter new task: ")
        tasks.append(task)
        print("✅ Task added successfully.")

    elif choice == "3":
        if len(tasks) == 0:
            print("\n❌ No tasks to delete.")

        else:
            print("\n📋 Your Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            try:
                task_number = int(input("Enter task number to delete: "))

                if 1 <= task_number <= len(tasks):
                    removed_task = tasks.pop(task_number - 1)
                    print(f"🗑️ '{removed_task}' deleted successfully.")

                else:
                    print("❌ Invalid task number.")

            except ValueError:
                print("❌ Please enter a valid number.")

    elif choice == "4":
        print("👋 Exiting To-Do List App.")
        break

    else:
        print("❌ Invalid choice. Please try again.")