"""
Demo script showing all 5 required features in action
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from task_manager import TaskManager


def demo_all_features():
    print("DEMO: In-Memory Python Console Todo App\n")
    print("="*50)

    # Initialize the task manager
    tm = TaskManager()

    # 1. Add New Task
    print("1. ADDING NEW TASKS:")
    id1 = tm.add_task("Buy groceries")
    id2 = tm.add_task("Walk the dog")
    id3 = tm.add_task("Finish project documentation")
    print(f"   - Added task: ID {id1}: Buy groceries")
    print(f"   - Added task: ID {id2}: Walk the dog")
    print(f"   - Added task: ID {id3}: Finish project documentation")

    # 2. List All Tasks
    print("\n2. LISTING ALL TASKS:")
    tasks = tm.list_tasks()
    for task in tasks:
        print(f"   {task}")

    # 3. Update Task by ID
    print(f"\n3. UPDATING TASK BY ID:")
    print(f"   Before: {tm.get_task(id2)}")
    tm.update_task(id2, "Walk the dog in the morning")
    print(f"   After update: {tm.get_task(id2)}")

    # 4. Mark Task as Complete
    print(f"\n4. MARKING TASKS COMPLETE/INCOMPLETE:")
    print(f"   Before: {tm.get_task(id1)}")
    tm.mark_task_complete(id1)
    print(f"   After marking complete: {tm.get_task(id1)}")

    # Toggle another task
    print(f"   Before: {tm.get_task(id3)}")
    tm.toggle_task_status(id3)  # Mark as complete
    print(f"   After toggle: {tm.get_task(id3)}")

    # 5. Delete Task
    print(f"\n5. DELETING A TASK:")
    print("   Before deletion:")
    for task in tm.list_tasks():
        print(f"   {task}")
    tm.delete_task(id2)
    print(f"   After deleting task {id2}:")
    remaining_tasks = tm.list_tasks()
    for task in remaining_tasks:
        print(f"   {task}")

    # Show final state
    print(f"\nFINAL STATE - All remaining tasks:")
    for task in tm.list_tasks():
        print(f"   {task}")

    print(f"\nDemo completed! All 5 required features demonstrated:")
    print("- Add new task [X]")
    print("- List all tasks [X]")
    print("- Update task by ID [X]")
    print("- Mark task complete/incomplete [X]")
    print("- Delete task by ID [X]")


if __name__ == "__main__":
    demo_all_features()