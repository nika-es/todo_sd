from todo_sd.model.task import Task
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
        """Check project name and description length."""
        try:
            validate_length("Project name", self.name, 30)
            validate_length("Project description", self.description, 150)
        except ValueError as e:
            raise ValidationError(str(e))

    def add_task(self, task: Task):
        """Add a new task to the project."""
        self.tasks.append(task)

    def delete_task(self, task_id):
        """Remove a task by its ID."""
        self.tasks = [t for t in self.tasks if t.id != task_id]

    def get_task(self, task_id):
        """Find and return a task by its ID."""
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise NotFoundError("Task not found.")

    def __repr__(self):
        return f"Project({self.id}, {self.name}, {len(self.tasks)} tasks)"
