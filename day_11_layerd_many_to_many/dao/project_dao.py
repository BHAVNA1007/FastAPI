from sqlalchemy.orm import Session
from models.project import Project


class ProjectDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, project: Project) -> Project:
        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)
        return project

    def get_by_id(self, project_id: int) -> Project | None:
        return self.db.query(Project).filter(Project.id == project_id).first()

    def get_by_title(self, title: str) -> Project | None:
        return self.db.query(Project).filter(Project.title == title).first()

    def get_all(self) -> list[Project]:
        return self.db.query(Project).all()

    def update(self, project: Project) -> Project:
        self.db.commit()
        self.db.refresh(project)
        return project

    def delete(self, project: Project) -> None:
        self.db.delete(project)
        self.db.commit()