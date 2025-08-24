import os

# File to store tasks
TASK_FILE = "tasks.txt"

# Load tasks from file
def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    with open(TASK_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]

# Save tasks to file
def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

# Display menu
def show_menu():
    print("\n📌 TO-DO LIST APP")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")

# Main program
def main():
    tasks = load_tasks()
    
    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            print("\nYour Tasks:")
            if not tasks:
                print("No tasks found ✅")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")

        elif choice == "2":
            task = input("Enter new task: ")
            tasks.append(task)
            save_tasks(tasks)
            print("Task added ✅")

        elif choice == "3":
            if not tasks:
                print("No tasks to remove ❌")
            else:
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task}")
                try:
                    index = int(input("Enter task number to remove: "))
                    removed = tasks.pop(index-1)
                    save_tasks(tasks)
                    print(f"Removed: {removed} ✅")
                except (ValueError, IndexError):
                    print("Invalid input ❌")

        elif choice == "4":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice ❌")

if __name__ == "__main__":
    main()
