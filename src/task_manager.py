"""
Task Manager Module for the In-Memory Python Console Todo App
Handles all core task operations: add, list, update, delete, mark complete/incomplete
"""

from typing import Dict, List, Optional


class Task:
    """Represents a single task with ID, description, and completion status"""

    def __init__(self, task_id: int, description: str, completed: bool = False):
        self.id = task_id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "X" if self.completed else " "
        return f"[{status}] {self.id}. {self.description}"


class TaskManager:
    """Manages all tasks in memory with CRUD operations"""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1

    def add_task(self, description: str) -> int:
        """
        Add a new task with the given description
        Returns the ID of the newly created task
        """
        task_id = self.next_id
        self.tasks[task_id] = Task(task_id, description, completed=False)
        self.next_id += 1
        return task_id

    def list_tasks(self) -> List[Task]:
        """Return a list of all tasks sorted by ID"""
        return sorted(self.tasks.values(), key=lambda x: x.id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID, returns None if not found"""
        return self.tasks.get(task_id)

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update a task's description by ID
        Returns True if successful, False if task doesn't exist
        """
        if task_id in self.tasks:
            self.tasks[task_id].description = new_description
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID
        Returns True if successful, False if task doesn't exist
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete by ID
        Returns True if successful, False if task doesn't exist
        """
        if task_id in self.tasks:
            self.tasks[task_id].completed = True
            return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete by ID
        Returns True if successful, False if task doesn't exist
        """
        if task_id in self.tasks:
            self.tasks[task_id].completed = False
            return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle a task's completion status by ID
        Returns True if successful, False if task doesn't exist
        """
        if task_id in self.tasks:
            self.tasks[task_id].completed = not self.tasks[task_id].completed
            return True
        return False

    def task_exists(self, task_id: int) -> bool:
        """Check if a task exists by ID"""
        return task_id in self.tasks