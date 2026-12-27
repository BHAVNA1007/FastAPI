from sqlalchemy import asc, desc
from sqlalchemy.orm import Session
from models.course import Course


class CourseDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, course: Course) -> Course:
        self.db.add(course)
        self.db.commit()
        self.db.refresh(course)
        return course

    def get_all(self) -> list[Course]:
        return self.db.query(Course).all()

    def get_by_id(self, course_id: int) -> Course | None:
        return self.db.query(Course).filter(Course.course_id == course_id).first()

    def get_by_title(self, title: str) -> Course | None:
        return self.db.query(Course).filter(Course.title == title).first()

    def get_by_category(self, category: str) -> list[Course]:
        return self.db.query(Course).filter(Course.category == category).all()

    def get_by_duration_range(self, min_dur: int, max_dur: int) -> list[Course]:
        return (
            self.db.query(Course)
            .filter(Course.duration >= min_dur, Course.duration <= max_dur)
            .all()
        )

    def search_by_title(self, title: str) -> list[Course]:
        return self.db.query(Course).filter(Course.title.ilike(f"%{title}%")).all()

    def filter_category_min_duration(self, category: str | None, min_duration: int | None) -> list[Course]:
        query = self.db.query(Course)
        if category:
            query = query.filter(Course.category == category)
        if min_duration is not None:
            query = query.filter(Course.duration >= min_duration)
        return query.all()

    def get_sorted(self, sort_by: str, order: str) -> list[Course]:
        column_map = {
            "course_id": Course.course_id,
            "title": Course.title,
            "category": Course.category,
            "duration": Course.duration,
        }
        col = column_map.get(sort_by, Course.course_id)
        direction = desc(col) if order.lower() == "desc" else asc(col)
        return self.db.query(Course).order_by(direction).all()

    def exists_by_title(self, title: str) -> bool:
        return self.db.query(Course).filter(Course.title == title).first() is not None

    def count_by_category(self, category: str) -> int:
        return self.db.query(Course).filter(Course.category == category).count()

    def title_starts_with(self, prefix: str) -> list[Course]:
        return self.db.query(Course).filter(Course.title.ilike(f"{prefix}%")).all()

    def title_ends_with(self, suffix: str) -> list[Course]:
        return self.db.query(Course).filter(Course.title.ilike(f"%{suffix}")).all()

    def filter_multiple(
        self,
        category: str | None = None,
        prefix: str | None = None,
        min_duration: int | None = None,
    ) -> list[Course]:
        query = self.db.query(Course)
        if category:
            query = query.filter(Course.category == category)
        if prefix:
            query = query.filter(Course.title.ilike(f"{prefix}%"))
        if min_duration is not None:
            query = query.filter(Course.duration >= min_duration)
        return query.all()

    def update(self, course: Course) -> Course:
        self.db.commit()
        self.db.refresh(course)
        return course

    def delete(self, course: Course) -> None:
        self.db.delete(course)
        self.db.commit()