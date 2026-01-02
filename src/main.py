"""
Main Entry Point for the In-Memory Python Console Todo App
Provides a menu-driven interface for task management
"""

from task_manager import TaskManager


def display_menu():
    """Display the main menu options"""
    print("\n" + "="*50)
    print("           TODO APPLICATION")
    print("="*50)
    print("1. Add new task")
    print("2. List all tasks")
    print("3. Update task by ID")
    print("4. Delete task by ID")
    print("5. Mark task as complete/incomplete")
    print("6. Exit")
    print("="*50)


def get_user_choice() -> int:
    """Get and validate user's menu choice"""
    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Please enter a number between 1 and 6.")
        except ValueError:
            print("Please enter a valid number.")


def add_task_interface(task_manager: TaskManager):
    """Handle adding a new task"""
    description = input("Enter task description: ").strip()
    if description:
        task_id = task_manager.add_task(description)
        print(f"Task added successfully with ID: {task_id}")
    else:
        print("Task description cannot be empty!")


def list_tasks_interface(task_manager: TaskManager):
    """Handle listing all tasks"""
    tasks = task_manager.list_tasks()
    if not tasks:
        print("\nNo tasks found.")
    else:
        print("\n" + "-"*50)
        print("TASKS:")
        print("-"*50)
        for task in tasks:
            print(task)
        print("-"*50)


def update_task_interface(task_manager: TaskManager):
    """Handle updating a task by ID"""
    try:
        task_id = int(input("Enter task ID to update: "))
        if not task_manager.task_exists(task_id):
            print(f"Task with ID {task_id} does not exist!")
            return

        new_description = input("Enter new task description: ").strip()
        if new_description:
            if task_manager.update_task(task_id, new_description):
                print(f"Task {task_id} updated successfully!")
            else:
                print(f"Failed to update task {task_id}")
        else:
            print("Task description cannot be empty!")
    except ValueError:
        print("Please enter a valid task ID (number).")


def delete_task_interface(task_manager: TaskManager):
    """Handle deleting a task by ID"""
    try:
        task_id = int(input("Enter task ID to delete: "))
        if task_manager.task_exists(task_id):
            confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ")
            if confirm.lower() in ['y', 'yes']:
                if task_manager.delete_task(task_id):
                    print(f"Task {task_id} deleted successfully!")
                else:
                    print(f"Failed to delete task {task_id}")
            else:
                print("Deletion cancelled.")
        else:
            print(f"Task with ID {task_id} does not exist!")
    except ValueError:
        print("Please enter a valid task ID (number).")


def mark_task_interface(task_manager: TaskManager):
    """Handle marking a task as complete/incomplete"""
    try:
        task_id = int(input("Enter task ID to toggle status: "))
        if task_manager.task_exists(task_id):
            # Get current status before toggling
            current_status = task_manager.get_task(task_id).completed
            if task_manager.toggle_task_status(task_id):
                new_status = task_manager.get_task(task_id).completed
                status_str = "completed" if new_status else "incomplete"
                print(f"Task {task_id} marked as {status_str}!")
            else:
                print(f"Failed to update task {task_id}")
        else:
            print(f"Task with ID {task_id} does not exist!")
    except ValueError:
        print("Please enter a valid task ID (number).")


def main():
    """Main application function"""
    task_manager = TaskManager()

    print("Welcome to the In-Memory Python Console Todo App!")

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == 1:
            add_task_interface(task_manager)
        elif choice == 2:
            list_tasks_interface(task_manager)
        elif choice == 3:
            update_task_interface(task_manager)
        elif choice == 4:
            delete_task_interface(task_manager)
        elif choice == 5:
            mark_task_interface(task_manager)
        elif choice == 6:
            print("Thank you for using the Todo App. Goodbye!")
            break


if __name__ == "__main__":
    main()