from app.models.project import Project
from app.repositories.project_repository import ProjectRepository
from app.db.session import get_session


class ProjectService:
    def __init__(self):
        self.session = get_session()
        self.repository = ProjectRepository(self.session)

    def create_project(self, name: str, description: str = ""):
        project = Project(name=name, description=description)
        return self.repository.create(project)

    def list_projects(self):
        return self.repository.list()

    def get_project(self, project_id: int):
        return self.repository.get(project_id)

    def delete_project(self, project_id: int):
        return self.repository.delete(project_id)
