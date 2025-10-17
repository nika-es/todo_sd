from .task import Task
from todo_sd.utils.validators import validate_length
from todo_sd.utils.exceptions import ValidationError, NotFoundError


class Project:
    def __init__(self, id, name, description=""):
        self.id = id
        self.name = name
        self.description = description
        self.tasks = []
        self.validate()

    def validate(self):
        if len(self.name) > 30:
            raise ValueError("Project name cannot exceed 30 characters.")
        if len(self.description) > 150:
            raise ValueError("Project description cannot exceed 150 characters.")

    def add_task(self, task: Task):
        self.tasks.append(task)

    def delete_task(self, task_id):
        self.tasks = [t for t in self.tasks if t.id != task_id]

    def get_task(self, task_id):
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise ValueError("Task not found.")

    def __repr__(self):
        return f"Project({self.id}, {self.name}, {len(self.tasks)} tasks)"
