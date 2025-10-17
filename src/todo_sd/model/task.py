from datetime import datetime
from todo_sd.utils.validators import validate_length
from todo_sd.utils.exceptions import ValidationError


class Task:
    VALID_STATUSES = {"todo", "doing", "done"}

    def __init__(self, id, title, description="", status="todo", deadline=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.deadline = deadline
        self.validate()

    def validate(self):
        """Ensure title, description, status, and deadline are valid."""
        try:
            validate_length("Title", self.title, 30)
            validate_length("Description", self.description, 150)
        except ValueError as e:
            raise ValidationError(str(e))

        if self.status not in self.VALID_STATUSES:
            raise ValidationError(f"Status must be one of {self.VALID_STATUSES}.")
        if self.deadline and not isinstance(self.deadline, datetime):
            raise ValidationError("Deadline must be a datetime object.")

    def update(self, **kwargs):
        """Update task fields and revalidate."""
        for key, value in kwargs.items():
            setattr(self, key, value)
        self.validate()

    def __repr__(self):
        return f"Task({self.id}, {self.title}, {self.status})"
