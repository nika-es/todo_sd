from app.models.project import Project

class ProjectRepository:
    def __init__(self, session):
        self.session = session

    def create(self, project):
        self.session.add(project)
        self.session.commit()
        return project

    def list(self):
        return self.session.query(Project).all()

    def get(self, project_id):
        return self.session.query(Project).filter_by(id=project_id).first()
