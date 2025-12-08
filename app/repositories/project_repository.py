from app.exceptions.not_found import NotFoundError
from app.models.project import Project


class ProjectRepository:
    def __init__(self, session):
        self.session = session

    def create(self, project: Project):
        self.session.add(project)
        self.session.commit()
        self.session.refresh(project)
        return project

    def list(self):
        return self.session.query(Project).all()

    def get(self, project_id: int):
        project = self.session.query(Project).filter(Project.id == project_id).first()
        if not project:
            raise NotFoundError("Project not found")
        return project

    def delete(self, project_id: int):
        project = self.get(project_id)
        self.session.delete(project)
        self.session.commit()
        return True
