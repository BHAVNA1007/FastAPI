from sqlalchemy.orm import Session
from dao.course_dao import CourseDAO
from dao.module_dao import ModuleDAO
from exceptions.exceptions import (
    CourseNotFoundException,
    DuplicateModuleTitleException,
    InvalidDurationException,
    ModuleNotFoundException,
)
from models.module import Module
from schemas.module_schema import (
    CountResponse,
    ExistsResponse,
    ModuleCreate,
    ModuleUpdate,
)


class ModuleService:
    def __init__(self, db: Session):
        self.module_dao = ModuleDAO(db)
        self.course_dao = CourseDAO(db)

    @staticmethod
    def _validate_duration(duration: int) -> None:
        if duration < 1:
            raise InvalidDurationException("Duration must be at least 1 hour")

    def get_all_modules(self) -> list[Module]:
        return self.module_dao.get_all()

    def get_module_by_id(self, module_id: int) -> Module:
        module = self.module_dao.get_by_id(module_id)
        if not module:
            raise ModuleNotFoundException(f"Module not found with id {module_id}")
        return module

    def create_module(self, payload: ModuleCreate) -> Module:
        self._validate_duration(payload.duration)
        module = Module(
            title=payload.title,
            difficulty=payload.difficulty,
            duration=payload.duration,
            course_id=None,
        )
        return self.module_dao.create(module)

    def update_module(self, module_id: int, payload: ModuleUpdate) -> Module:
        module = self.get_module_by_id(module_id)

        if payload.duration is not None:
            self._validate_duration(payload.duration)
            module.duration = payload.duration

        target_course_id = (
            payload.course_id if payload.course_id is not None else module.course_id
        )
        if payload.course_id is not None:
            if not self.course_dao.get_by_id(payload.course_id):
                raise CourseNotFoundException(f"Course not found with id {payload.course_id}")

        target_title = payload.title if payload.title is not None else module.title
        if target_course_id is not None and self.module_dao.exists_in_course_by_title(
            target_course_id, target_title, exclude_module_id=module_id
        ):
            raise DuplicateModuleTitleException(
                f"Module '{target_title}' already exists in course {target_course_id}"
            )

        if payload.title is not None:
            module.title = payload.title
        if payload.difficulty is not None:
            module.difficulty = payload.difficulty
        if payload.course_id is not None:
            module.course_id = payload.course_id

        return self.module_dao.update(module)

    def delete_module(self, module_id: int) -> None:
        module = self.get_module_by_id(module_id)
        self.module_dao.delete(module)

    def delete_module_by_title(self, title: str) -> None:
        module = self.module_dao.get_by_title(title)
        if not module:
            raise ModuleNotFoundException(f"Module not found with title '{title}'")
        self.module_dao.delete(module)

    def get_by_course(self, course_id: int) -> list[Module]:
        return self.module_dao.get_by_course_id(course_id)

    def search_by_keyword(self, keyword: str) -> list[Module]:
        return self.module_dao.search_by_keyword(keyword)

    def filter_difficulty_min_duration(
        self, difficulty: str | None, min_duration: int | None
    ) -> list[Module]:
        return self.module_dao.filter_difficulty_min_duration(difficulty, min_duration)

    def get_by_duration_range(self, min_dur: int, max_dur: int) -> list[Module]:
        return self.module_dao.get_by_duration_range(min_dur, max_dur)

    def exists_by_title(self, title: str) -> ExistsResponse:
        return ExistsResponse(exists=self.module_dao.exists_by_title(title))

    def count_by_difficulty(self, difficulty: str) -> CountResponse:
        return CountResponse(
            label=difficulty,
            count=self.module_dao.count_by_difficulty(difficulty),
        )

    def title_starts_with(self, prefix: str) -> list[Module]:
        return self.module_dao.title_starts_with(prefix)

    def title_ends_with(self, suffix: str) -> list[Module]:
        return self.module_dao.title_ends_with(suffix)

    def filter_multiple(
        self,
        difficulty: str | None = None,
        prefix: str | None = None,
        min_duration: int | None = None,
    ) -> list[Module]:
        return self.module_dao.filter_multiple(difficulty, prefix, min_duration)