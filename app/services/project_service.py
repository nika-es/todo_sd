from app.models.project import Project

class ProjectService:
    def __init__(self, repo):
        self.repo = repo

    def create_project(self, name, description):
        project = Project(name=name, description=description)
        return self.repo.create(project)

    def list_projects(self):
        return self.repo.list()
