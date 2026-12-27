from sqlalchemy.orm import Session
from models.module import Module


class ModuleDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, module: Module) -> Module:
        self.db.add(module)
        self.db.commit()
        self.db.refresh(module)
        return module

    def get_all(self) -> list[Module]:
        return self.db.query(Module).all()

    def get_by_id(self, module_id: int) -> Module | None:
        return self.db.query(Module).filter(Module.module_id == module_id).first()

    def get_by_title(self, title: str) -> Module | None:
        return self.db.query(Module).filter(Module.title == title).first()

    def get_by_course_id(self, course_id: int) -> list[Module]:
        return self.db.query(Module).filter(Module.course_id == course_id).all()

    def exists_in_course_by_title(
        self, course_id: int, title: str, exclude_module_id: int | None = None
    ) -> bool:
        query = self.db.query(Module).filter(
            Module.course_id == course_id,
            Module.title == title,
        )
        if exclude_module_id is not None:
            query = query.filter(Module.module_id != exclude_module_id)
        return query.first() is not None

    def search_by_keyword(self, keyword: str) -> list[Module]:
        return self.db.query(Module).filter(Module.title.ilike(f"%{keyword}%")).all()

    def filter_difficulty_min_duration(
        self, difficulty: str | None, min_duration: int | None
    ) -> list[Module]:
        query = self.db.query(Module)
        if difficulty:
            query = query.filter(Module.difficulty == difficulty)
        if min_duration is not None:
            query = query.filter(Module.duration >= min_duration)
        return query.all()

    def get_by_duration_range(self, min_dur: int, max_dur: int) -> list[Module]:
        return (
            self.db.query(Module)
            .filter(Module.duration >= min_dur, Module.duration <= max_dur)
            .all()
        )

    def exists_by_title(self, title: str) -> bool:
        return self.db.query(Module).filter(Module.title == title).first() is not None

    def count_by_difficulty(self, difficulty: str) -> int:
        return self.db.query(Module).filter(Module.difficulty == difficulty).count()

    def title_starts_with(self, prefix: str) -> list[Module]:
        return self.db.query(Module).filter(Module.title.ilike(f"{prefix}%")).all()

    def title_ends_with(self, suffix: str) -> list[Module]:
        return self.db.query(Module).filter(Module.title.ilike(f"%{suffix}")).all()

    def filter_multiple(
        self,
        difficulty: str | None = None,
        prefix: str | None = None,
        min_duration: int | None = None,
    ) -> list[Module]:
        query = self.db.query(Module)
        if difficulty:
            query = query.filter(Module.difficulty == difficulty)
        if prefix:
            query = query.filter(Module.title.ilike(f"{prefix}%"))
        if min_duration is not None:
            query = query.filter(Module.duration >= min_duration)
        return query.all()

    def update(self, module: Module) -> Module:
        self.db.commit()
        self.db.refresh(module)
        return module

    def delete(self, module: Module) -> None:
        self.db.delete(module)
        self.db.commit()