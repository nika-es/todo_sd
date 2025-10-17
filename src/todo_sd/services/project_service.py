import os
from dotenv import load_dotenv
from todo_sd.model.project import Project  

load_dotenv()
MAX_PROJECTS = int(os.getenv("MAX_NUMBER_OF_PROJECT", 10))

class ToDoList:
    def __init__(self):
        self.projects = []
        self.next_id = 1

    def create_project(self, name, description=""):
        if len(self.projects) >= MAX_PROJECTS:
            raise ValueError("Maximum number of projects reached.")
        if any(p.name == name for p in self.projects):
            raise ValueError("Duplicate project name.")
        project = Project(self.next_id, name, description)
        self.projects.append(project)
        self.next_id += 1
        return project

    def delete_project(self, project_id):
        for p in self.projects:
            if p.id == project_id:
                self.projects.remove(p)
                return
        raise ValueError("Project not found.")

    def list_projects(self):
        return self.projects
