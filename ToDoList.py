def task():
    tasks = []
    print("Welcome to the To Do List!")
    print("Enter your task:")
    print("1. Add a task")
    print("2. Update a task")
    print("3. Delete a task")
    print("4. View all tasks")
    print("5. Exit")

    while True:
        choice = input("Enter your choice: ")
        if choice == "1":
            task_name = input("Enter the task name: ")
            tasks.append(task_name)
            print(f"Task '{task_name}' added successfully!")
        elif choice == "2":
            task_name = input("Enter the task name to update: ")
            if tasks_name in tasks:
                new_task_name = input("Enter the new task name: ")
                index = tasks.index(task_name)
                tasks[index] = new_task_name
                print(f"Task '{task_name}' updated to '{new_task_name}' successfully!")
            else:
                print(f"Task '{task_name}' not found!")
        elif choice == "3":
            task_name = input("Enter the task name to delete: ")
            if task_name in tasks:
                tasks.remove(task_name)
                print(f"Task '{task_name}' deleted successfully!")
            else:
                print(f"Task '{task_name}' not found!")
        elif choice == "4":
            if tasks:
                print("Your tasks are:")
                for t in tasks:
                    print(t)
            else:
                print("No tasks found!")
        elif choice == "5":
            print("Exiting the To Do List. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    task()
       
   

       
                     

