from sqlalchemy import desc, func
from sqlalchemy.orm import Session
from app.models.recipe import Recipe


class RecipeDAO:
    def __init__(self, db: Session):
        self.db = db

    def save(self, recipe: Recipe) -> Recipe:
        self.db.add(recipe)
        self.db.commit()
        self.db.refresh(recipe)
        return recipe

    def find_all(self) -> list[Recipe]:
        return self.db.query(Recipe).all()


    def find_by_name_containing_ignore_case(self, name:str) -> list[Recipe]:
        return(
            self.db.query(Recipe)
            .filter(func.lower(Recipe.name).like(f"%{name.lower()}%"))
            .all()
        )    

    def find_by_cuisine_and_difficulty(self, cuisine: str, difficulty: str) ->list[Recipe]:
        return(
            self.db.query(Recipe)
            .filter(Recipe.cuisine == cuisine, Recipe.difficulty == difficulty)
            .all()
        )


    def find_by_rating_greater_then_equal(self, min_rating: float) -> list[Recipe]:
        return self.db.query(Recipe).filter(Recipe.rating >= min_rating).all()


    def find_by_prep_time_between(self, min_time: int, max_time: int) -> list[Recipe]:
        return (
            self.db.query(Recipe)
            .filter(Recipe.prep_time.between(min_time, max_time))
            .all()
        )


    def find_by_vegetarian(self, is_veg: bool) -> list[Recipe]:
        return self.db.query(Recipe).filter(Recipe.vegetarian == is_veg).all()


    def find_all_by_order_by_rating_desc(self) ->list[Recipe]:
        return self.db.query(Recipe).order_by(desc(Recipe.rating)).all()


    def count_by_cuisine(self, cuisine: str) -> int:
        return self.db.query(func.count(Recipe.id)).filter(Recipe.cuisine == cuisine).scalar()

    def exists_by_name(self, name: str) -> bool:
        return(
            self.db.query(Recipe.id)
            .filter(func.lower(Recipe.name) == name.lower())
            .first()
            is not None
        )


    def delete_by_name(self, name: str) -> int:
        deleted = (
            self.db.query(Recipe)
            .filter(func.lower(Recipe.name) == name.lower())
            .delete(synchronize_session=False)
        )
        self.db.commit()
        return deleted


    def delete_by_cuisine(self, cuisine: str) -> int:
        deleted = (
            self.db.query(Recipe)
            .filter(Recipe.cuisine == cuisine)
            .delete(synchronize_session=False)
        )

        self.db.commit()
        return deleted


    def find_by_created_by(self, created_by: str) -> list[Recipe]:
        return self.db.query(Recipe).filter(Recipe.created_by == created_by).all()


    def find_complex_filter(
        self, cuisine: str, min_rating: float, max_time: int, is_veg: bool
    ) -> list[Recipe]:
        return (
            self.db.query(Recipe)
            .filter(
                Recipe.cuisine == cuisine,
                Recipe.rating >= min_rating,
                Recipe.prep_time <= max_time,
                Recipe.vegetarian == is_veg,
            )
            .all()
        )


    def find_top5_by_order_by_rating_desc(self) -> list[Recipe]:
        return self.db.query(Recipe).order_by(desc(Recipe.rating)).limit(5).all()

    def find_top3_by_order_by_id_desc(self) -> list[Recipe]:
        return self.db.query(Recipe).order_by(desc(Recipe.id)).limit(3).all()   