from sqlalchemy.orm import Session
from dao.course_dao import CourseDAO
from dao.module_dao import ModuleDAO
from exceptions.exceptions import (
    CourseNotFoundException,
    DuplicateModuleTitleException,
    InvalidDurationException,
    ModuleNotFoundException,
)
from models.course import Course
from models.module import Module
from schemas.course_schema import CourseCreate, CourseUpdate
from schemas.module_schema import CountResponse, ExistsResponse, ModuleCreate


class CourseService:
    def __init__(self, db: Session):
        self.course_dao = CourseDAO(db)
        self.module_dao = ModuleDAO(db)

    @staticmethod
    def _validate_duration(duration: int) -> None:
        if duration < 1:
            raise InvalidDurationException("Duration must be at least 1 hour")

    def get_all_courses(self) -> list[Course]:
        return self.course_dao.get_all()

    def get_course_by_id(self, course_id: int) -> Course:
        course = self.course_dao.get_by_id(course_id)
        if not course:
            raise CourseNotFoundException(f"Course not found with id {course_id}")
        return course

    def create_course(self, payload: CourseCreate) -> Course:
        self._validate_duration(payload.duration)
        course = Course(
            title=payload.title,
            category=payload.category,
            duration=payload.duration,
        )
        return self.course_dao.create(course)

    def update_course(self, course_id: int, payload: CourseUpdate) -> Course:
        course = self.get_course_by_id(course_id)
        if payload.duration is not None:
            self._validate_duration(payload.duration)
            course.duration = payload.duration
        if payload.title is not None:
            course.title = payload.title
        if payload.category is not None:
            course.category = payload.category
        return self.course_dao.update(course)

    def delete_course(self, course_id: int) -> None:
        course = self.get_course_by_id(course_id)
        self.course_dao.delete(course)

    def delete_course_by_title(self, title: str) -> None:
        course = self.course_dao.get_by_title(title)
        if not course:
            raise CourseNotFoundException(f"Course not found with title '{title}'")
        self.course_dao.delete(course)

    def get_by_category(self, category: str) -> list[Course]:
        return self.course_dao.get_by_category(category)

    def get_by_duration_range(self, min_dur: int, max_dur: int) -> list[Course]:
        return self.course_dao.get_by_duration_range(min_dur, max_dur)

    def search_by_title(self, title: str) -> list[Course]:
        return self.course_dao.search_by_title(title)

    def filter_category_min_duration(
        self, category: str | None, min_duration: int | None
    ) -> list[Course]:
        return self.course_dao.filter_category_min_duration(category, min_duration)

    def get_sorted(self, sort_by: str, order: str) -> list[Course]:
        return self.course_dao.get_sorted(sort_by, order)

    def exists_by_title(self, title: str) -> ExistsResponse:
        return ExistsResponse(exists=self.course_dao.exists_by_title(title))

    def count_by_category(self, category: str) -> CountResponse:
        return CountResponse(
            label=category,
            count=self.course_dao.count_by_category(category),
        )

    def title_starts_with(self, prefix: str) -> list[Course]:
        return self.course_dao.title_starts_with(prefix)

    def title_ends_with(self, suffix: str) -> list[Course]:
        return self.course_dao.title_ends_with(suffix)

    def filter_multiple(
        self,
        category: str | None = None,
        prefix: str | None = None,
        min_duration: int | None = None,
    ) -> list[Course]:
        return self.course_dao.filter_multiple(category, prefix, min_duration)

    def add_module_to_course(self, course_id: int, payload: ModuleCreate) -> Module:
        course = self.get_course_by_id(course_id)
        self._validate_duration(payload.duration)
        if self.module_dao.exists_in_course_by_title(course_id, payload.title):
            raise DuplicateModuleTitleException(
                f"Module '{payload.title}' already exists in course {course_id}"
            )
        module = Module(
            title=payload.title,
            difficulty=payload.difficulty,
            duration=payload.duration,
            course_id=course.course_id,
        )
        return self.module_dao.create(module)

    def get_modules_in_course(self, course_id: int) -> list[Module]:
        self.get_course_by_id(course_id)
        return self.module_dao.get_by_course_id(course_id)

    def move_module_to_course(self, new_course_id: int, module_id: int) -> Module:
        target_course = self.get_course_by_id(new_course_id)
        module = self.module_dao.get_by_id(module_id)
        if not module:
            raise ModuleNotFoundException(f"Module not found with id {module_id}")
        if self.module_dao.exists_in_course_by_title(
            new_course_id, module.title, exclude_module_id=module_id
        ):
            raise DuplicateModuleTitleException(
                f"Module '{module.title}' already exists in course {new_course_id}"
            )
        module.course_id = target_course.course_id
        return self.module_dao.update(module)