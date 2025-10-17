
from datetime import datetime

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
        if len(self.title) > 30:
            raise ValueError("Title cannot exceed 30 characters.")
        if len(self.description) > 150:
            raise ValueError("Description cannot exceed 150 characters.")
        if self.status not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}.")
        if self.deadline and not isinstance(self.deadline, datetime):
            raise ValueError("Deadline must be a datetime object.")

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        self.validate()

    def __repr__(self):
        return f"Task({self.id}, {self.title}, {self.status})"
