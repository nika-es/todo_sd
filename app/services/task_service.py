from datetime import datetime
from app.models.task import Task
from app.repositories.task_repository import TaskRepository
from app.db.session import get_session


class TaskService:
    def __init__(self):
        self.session = get_session()
        self.repository = TaskRepository(self.session)

    def add_task(self, project_id: int, title: str, description="", deadline=None):
        deadline_dt = None
        if deadline:
            deadline_dt = datetime.strptime(deadline, "%Y-%m-%d")

        task = Task(
            title=title,
            description=description,
            project_id=project_id,
            deadline=deadline_dt
        )
        return self.repository.create(task)

    def list_tasks(self, project_id: int):
        return self.repository.list_by_project(project_id)

    def edit_task(self, task_id: int, **kwargs):
        return self.repository.update(task_id, kwargs)

    def delete_task(self, task_id: int):
        return self.repository.delete(task_id)

    def change_status(self, task_id: int, new_status: str):
        return self.repository.update(task_id, {"status": new_status})
