"""
Test script to verify all 5 required features of the todo app
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from task_manager import TaskManager


def test_add_task():
    """Test adding new tasks"""
    print("Testing: Add New Task")
    tm = TaskManager()

    # Add first task
    id1 = tm.add_task("First task")
    assert id1 == 1, f"Expected ID 1, got {id1}"
    assert tm.get_task(1) is not None, "Task 1 should exist"
    assert tm.get_task(1).description == "First task", "Task description should match"
    print("PASS: Add task test passed")


def test_list_tasks():
    """Test listing all tasks"""
    print("\nTesting: List All Tasks")
    tm = TaskManager()

    # Add some tasks
    tm.add_task("First task")
    tm.add_task("Second task")
    tm.add_task("Third task")

    tasks = tm.list_tasks()
    assert len(tasks) == 3, f"Expected 3 tasks, got {len(tasks)}"
    assert tasks[0].id == 1, "First task should have ID 1"
    assert tasks[1].id == 2, "Second task should have ID 2"
    assert tasks[2].id == 3, "Third task should have ID 3"
    print("PASS: List tasks test passed")


def test_update_task():
    """Test updating task by ID"""
    print("\nTesting: Update Task by ID")
    tm = TaskManager()

    # Add a task
    task_id = tm.add_task("Original task")

    # Update the task
    success = tm.update_task(task_id, "Updated task")
    assert success, "Update should succeed"
    assert tm.get_task(task_id).description == "Updated task", "Task description should be updated"

    # Try to update non-existent task
    success = tm.update_task(999, "Non-existent task")
    assert not success, "Update should fail for non-existent task"
    print("PASS: Update task test passed")


def test_delete_task():
    """Test deleting task by ID"""
    print("\nTesting: Delete Task by ID")
    tm = TaskManager()

    # Add some tasks
    tm.add_task("First task")
    task_id = tm.add_task("Task to delete")
    tm.add_task("Third task")

    # Verify all tasks exist
    assert len(tm.list_tasks()) == 3, "Should have 3 tasks initially"

    # Delete the middle task
    success = tm.delete_task(task_id)
    assert success, "Delete should succeed"
    assert len(tm.list_tasks()) == 2, "Should have 2 tasks after deletion"
    assert tm.get_task(task_id) is None, "Deleted task should not exist"

    # Try to delete non-existent task
    success = tm.delete_task(999)
    assert not success, "Delete should fail for non-existent task"
    print("PASS: Delete task test passed")


def test_mark_complete_incomplete():
    """Test marking task as complete/incomplete"""
    print("\nTesting: Mark Task Complete/Incomplete")
    tm = TaskManager()

    # Add a task
    task_id = tm.add_task("Task to mark")

    # Verify initial state
    task = tm.get_task(task_id)
    assert not task.completed, "Task should be initially incomplete"

    # Mark as complete
    success = tm.mark_task_complete(task_id)
    assert success, "Mark complete should succeed"
    assert tm.get_task(task_id).completed, "Task should be marked complete"

    # Mark as incomplete
    success = tm.mark_task_incomplete(task_id)
    assert success, "Mark incomplete should succeed"
    assert not tm.get_task(task_id).completed, "Task should be marked incomplete"

    # Test toggle functionality
    initial_status = tm.get_task(task_id).completed
    tm.toggle_task_status(task_id)
    assert tm.get_task(task_id).completed != initial_status, "Toggle should change status"

    # Try to mark non-existent task
    success = tm.mark_task_complete(999)
    assert not success, "Mark complete should fail for non-existent task"

    success = tm.mark_task_incomplete(999)
    assert not success, "Mark incomplete should fail for non-existent task"

    print("PASS: Mark complete/incomplete test passed")


def run_all_tests():
    """Run all tests"""
    print("Running tests for all 5 required features...\n")

    test_add_task()
    test_list_tasks()
    test_update_task()
    test_delete_task()
    test_mark_complete_incomplete()

    print("\nPASS: All tests passed! All 5 required features are working correctly.")


if __name__ == "__main__":
    run_all_tests()