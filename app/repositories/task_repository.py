from app.exceptions.not_found import NotFoundError
from app.models.task import Task


class TaskRepository:
    def __init__(self, session):
        self.session = session

    def create(self, task: Task):
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def list_by_project(self, project_id: int):
        return self.session.query(Task).filter(Task.project_id == project_id).all()

    def get(self, task_id: int):
        task = self.session.query(Task).filter(Task.id == task_id).first()
        if not task:
            raise NotFoundError("Task not found")
        return task

    def update(self, task_id: int, updates: dict):
        task = self.get(task_id)

        for key, value in updates.items():
            setattr(task, key, value)

        self.session.commit()
        return task

    def delete(self, task_id: int):
        task = self.get(task_id)
        self.session.delete(task)
        self.session.commit()
        return True
