from datetime import datetime
from dotenv import load_dotenv
import os
from app.models.project import Project
 

load_dotenv()
MAX_TASKS = int(os.getenv("MAX_NUMBER_OF_TASK", 50))

class TaskService:
    def __init__(self, project):
        self.project = project

    def add_task(self, title, description="", status="todo", deadline_str=None):
        if len(self.project.tasks) >= MAX_TASKS:
            raise ValueError("Maximum number of tasks reached for this project.")

        deadline = None
        if deadline_str:
            try:
                deadline = datetime.strptime(deadline_str, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Deadline must be in YYYY-MM-DD format.")

        new_id = len(self.project.tasks) + 1
        task = Task(new_id, title, description, status, deadline)
        self.project.add_task(task)
        return task

    def list_tasks(self):
        return self.project.tasks

    def delete_task(self, task_id):
        self.project.delete_task(task_id)

    def edit_task(self, task_id, **kwargs):
        task = self.project.get_task(task_id)
        task.update(**kwargs)
        return task

    def change_status(self, task_id, new_status):
        task = self.project.get_task(task_id)
        task.update(status=new_status)
        return task
