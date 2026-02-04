# q3.py
from typing import List


class StateError(Exception):
    """Raised when an operation is invalid for the task's current state."""


class AssignmentError(Exception):
    """Raised when a user tries to act on a task they are not assigned to."""


class Task:
    all_tasks: List["Task"] = []

    def __init__(self, title: str, description: str, assignee: "Staff"):
        self.title = title
        self.description = description
        self.assignee = assignee
        self.status = "NEW"
        self.history = []
        Task.all_tasks.append(self)

    def add_history(self, actor, action, note=None):
        self.history.append({
            "actor": actor.name,
            "action": action,
            "note": note
        })

    def submit(self, output: str, caller):
        # فقط Staff می‌تونه submit کنه
        from q3 import Staff  # جلوگیری از circular import
        if not isinstance(caller, Staff):
            raise PermissionError("Only staff can submit tasks.")
        if caller is not self.assignee:
            raise AssignmentError("Only the assignee can submit this task.")
        if self.status not in ("NEW", "REJECTED"):
            raise StateError("Task cannot be submitted in current state.")
        self.status = "SUBMITTED"
        self.add_history(caller, "submit", note=output)


class Staff:
    def __init__(self, name: str, emp_id: str, email: str):
        self.name = name
        self.emp_id = emp_id
        self.email = email

    def my_tasks(self):
        return [t for t in Task.all_tasks if t.assignee is self]

    def work(self, task: Task, note=None):
        if task.assignee is not self:
            raise AssignmentError("This task is not assigned to you.")
        if task.status not in ("NEW", "REJECTED"):
            raise StateError("Cannot work on this task in its current state.")
        task.add_history(self, "work", note=note)

    def submit_task(self, task: Task, output: str):
        task.submit(output, caller=self)


class Supervisor:
    def __init__(self, name: str, sup_id: str, email: str):
        self.name = name
        self.sup_id = sup_id
        self.email = email

    def create_task(self, title: str, description: str, assignee: Staff):
        return Task(title, description, assignee)

    def review(self, task: Task, note=None):
        if task.status != "SUBMITTED":
            raise StateError("Can only review submitted tasks.")
        task.add_history(self, "review", note=note)

    def finalize(self, task: Task, approved: bool, note=None):
        if task.status != "SUBMITTED":
            raise StateError("Can only finalize submitted tasks.")
        task.status = "APPROVED" if approved else "REJECTED"
        action = "finalize-approve" if approved else "finalize-reject"
        task.add_history(self, action, note=note)
