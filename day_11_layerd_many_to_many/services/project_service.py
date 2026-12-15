from sqlalchemy.orm import Session
from dao.project_dao import ProjectDAO
from exceptions.exceptions import AlreadyExistsException, NotFoundException
from models.project import Project
from schemas.project_schema import ProjectCreate, ProjectUpdate


class ProjectService:
    def __init__(self, db: Session):
        self.project_dao = ProjectDAO(db)

    def create_project(self, data: ProjectCreate) -> Project:
        if self.project_dao.get_by_title(data.title):
            raise AlreadyExistsException(f"Project '{data.title}' already exists")
        project = Project(title=data.title, description=data.description)
        return self.project_dao.create(project)

    def get_project(self, project_id: int) -> Project:
        project = self.project_dao.get_by_id(project_id)
        if not project:
            raise NotFoundException(f"Project with id {project_id} not found")
        return project

    def get_all_projects(self) -> list[Project]:
        return self.project_dao.get_all()

    def update_project(self, project_id: int, data: ProjectUpdate) -> Project:
        project = self.get_project(project_id)
        if data.title and data.title != project.title:
            if self.project_dao.get_by_title(data.title):
                raise AlreadyExistsException(f"Project '{data.title}' already exists")
            project.title = data.title
        if data.description is not None:
            project.description = data.description
        return self.project_dao.update(project)

    def delete_project(self, project_id: int) -> None:
        project = self.get_project(project_id)
        self.project_dao.delete(project)