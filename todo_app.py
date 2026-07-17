
#imports
import json
import os
from datetime import datetime

#Represents a single task in the to-do list
#(15/07/2026)
class Task:
    """Represents a single to-do task."""

    def __init__(self, title, description="", done=False, created_at=None):
        self.title = title
        self.description = description
        self.done = done
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M")
# marks the task as completed
    def mark_done(self):
        self.done = True
#marks the task as pending
    def mark_undone(self):
        self.done = False
#Convert the task into a dictionary for JSON storage [lol]
    def to_dict(self):
        """Convert Task object to a dictionary (for JSON storage)."""
        return {
            "title": self.title,
            "description": self.description,
            "done": self.done,
            "created_at": self.created_at,
        }
# Create a Task object from JSON data 
    @staticmethod
    def from_dict(data):
        """Create a Task object from a dictionary (loaded from JSON)."""
        return Task(
            title=data.get("title", ""),
            description=data.get("description", ""),
            done=data.get("done", False),
            created_at=data.get("created_at"),
        )
# Return a formatted string representation of the task (im so goated man trust me)
    def __str__(self):
        status = "✔" if self.done else "✘"
        return f"[{status}] {self.title} - {self.description} (added: {self.created_at})"

# Handles task management and file operations
class TodoList:
    """Manages a collection of Task objects and handles file I/O."""

    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    #  File I/O 
    def load_tasks(self):
        """Load tasks from the JSON file, if it exists."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(item) for item in data]
            except (json.JSONDecodeError, IOError):
                print("Warning: Could not read the tasks file. Starting fresh.")
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        """Save all tasks to the JSON file."""
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)

    #  Task Operations 
    def add_task(self, title, description=""):
        task = Task(title, description)
        self.tasks.append(task)
        self.save_tasks()
        print(f"Task added: '{title}'")

    def view_tasks(self):
        if not self.tasks:
            print("\nNo tasks found. Your list is empty!\n")
            return
        print("\n--- Your To-Do List ---")
        for i, task in enumerate(self.tasks, start=1):
            print(f"{i}. {task}")
        print()

    def mark_task_done(self, index):
        if self._valid_index(index):
            self.tasks[index - 1].mark_done()
            self.save_tasks()
            print(f"Task {index} marked as done.")

    def mark_task_undone(self, index):
        if self._valid_index(index):
            self.tasks[index - 1].mark_undone()
            self.save_tasks()
            print(f"Task {index} marked as not done.")

    def delete_task(self, index):
        if self._valid_index(index):
            removed = self.tasks.pop(index - 1)
            self.save_tasks()
            print(f"Deleted task: '{removed.title}'")

    def edit_task(self, index, new_title=None, new_description=None):
        if self._valid_index(index):
            task = self.tasks[index - 1]
            if new_title:
                task.title = new_title
            if new_description is not None:
                task.description = new_description
            self.save_tasks()
            print(f"Task {index} updated.")
# Helper Method
    def _valid_index(self, index):
        if 1 <= index <= len(self.tasks):
            return True
        print("Invalid task number.")
        return False

# Handles the console interface and user interaction
#(16/07/2026)
class TodoApp:
    """Handles the console menu and user interaction."""

    def __init__(self):
        self.todo_list = TodoList()
# Main Program
    def run(self):
        while True:
            self.print_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.handle_add()
            elif choice == "2":
                self.todo_list.view_tasks()
            elif choice == "3":
                self.handle_mark_done()
            elif choice == "4":
                self.handle_mark_undone()
            elif choice == "5":
                self.handle_edit()
            elif choice == "6":
                self.handle_delete()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
# This Prints the Menu
    def print_menu(self):
        print("=" * 35)
        print("        CONSOLE TO-DO APP")
        print("=" * 35)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Mark Task as Not Done")
        print("5. Edit Task")
        print("6. Delete Task")
        print("7. Exit")
# Menu Handlerss
    def handle_add(self):
        title = input("Enter task title: ").strip()
        if not title:
            print("Title cannot be empty.")
            return
        description = input("Enter task description (optional): ").strip()
        self.todo_list.add_task(title, description)

    def handle_mark_done(self):
        self.todo_list.view_tasks()
        index = self._get_index("Enter task number to mark as done: ")
        if index is not None:
            self.todo_list.mark_task_done(index)

    def handle_mark_undone(self):
        self.todo_list.view_tasks()
        index = self._get_index("Enter task number to mark as not done: ")
        if index is not None:
            self.todo_list.mark_task_undone(index)

    def handle_edit(self):
        self.todo_list.view_tasks()
        index = self._get_index("Enter task number to edit: ")
        if index is not None:
            new_title = input("Enter new title (leave blank to keep unchanged): ").strip()
            new_description = input("Enter new description (leave blank to keep unchanged): ").strip()
            self.todo_list.edit_task(
                index,
                new_title if new_title else None,
                new_description if new_description else None,
            )

    def handle_delete(self):
        self.todo_list.view_tasks()
        index = self._get_index("Enter task number to delete: ")
        if index is not None:
            self.todo_list.delete_task(index)
# Utility
    def _get_index(self, prompt):
        raw = input(prompt).strip()
        if not raw.isdigit():
            print("Please enter a valid number.")
            return None
        return int(raw)


if __name__ == "__main__":
    app = TodoApp()
    app.run()


    #Author 
    #Priyanshu Patel
    #(17/07/2026) Trouble Shooting
    #End Of Program!
