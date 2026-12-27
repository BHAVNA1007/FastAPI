from sqlalchemy.orm import Session
from app.dao.recipe_dao import RecipeDAO
from app.models.recipe import Recipe
from app.schemas.recipe import RecipeCreate, RecipeResponse
from app.exceptions import InvalidParameterException, ResourceNotFoundException




class RecipeService:
    def __init__(self, db: Session):
        self.dao = RecipeDAO(db)

    def add_recipe(self, payload: RecipeCreate) -> RecipeResponse:
        recipe = Recipe(
            name = payload.name,
            cuisine = payload.cuisine,
            difficulty = payload.difficulty,
            prep_time = payload.prepTime,
            vegetarian = payload.vegetarian,
            rating = payload.rating,
            created_by = payload.createdBy,
        )   
        return RecipeResponse.from_orm_model(self.dao.save(recipe)) 

    def get_all(self) -> list[RecipeResponse]:
        return [RecipeResponse.from_orm_model(r) for r in self.dao.find_all()]

    
    def search_by_name(self, name: str) -> list[RecipeResponse]:
        if not name.strip():
            raise InvalidParameterException("name must not be blank")
        return [
            RecipeResponse.from_orm_model(r)
            for r in self.dao.find_by_name_containing_ignore_case(name)
        ]

    def filter_by_cuisine_difficulty(self, cuisine: str, difficulty: str) -> list[RecipeResponse]:
        return[
            RecipeResponse.from_orm_model(r)
            for r in self.dao.find_by_cuisine_and_difficulty(cuisine, difficulty)
        ]


    def by_rating(self, min_rating: float) -> list[RecipeResponse]:
        if min_rating < 0 or min_rating > 5:
            raise InvalidParameterException("minRating must be between 0 and 5")

        return [
            RecipeResponse.from_orm_model(r)
            for r in self.dao.find_by_rating_greater_then_equal(min_rating)
        ]

    def by_time(self, min_time: int, max_time: int) -> list[RecipeResponse]:
        if min_time > max_time:
            raise InvalidParameterException("minTime cannot be greater then maxTime")

        return [
            RecipeResponse.from_orm_model(r)
            for r in self.dao.find_by_prep_time_between(min_time, max_time)
        ]


    def by_veg(self, is_veg: bool) -> list[RecipeResponse]:
        return [RecipeResponse.from_orm_model(r) for r in self.dao.find_by_vegetarian(is_veg)]


    def sorted_by_rating(self) -> list[RecipeResponse]:
        return [
            RecipeResponse.from_orm_model(r)
            for r in self.dao.find_all_by_order_by_rating_desc()
        ]


    def count_by_cuisine(self, cuisine: str) -> int:
        return self.dao.count_by_cuisine(cuisine)
    

    def exists_by_name(self, name: str) -> bool:
        if not self.dao.exists_by_name(name):
            raise ResourceNotFoundException(f"Recipe not found with name: {name}")
        return True


    def delete_by_name(self, name: str) -> None:
        if self.dao.delete_by_name(name) == 0:
            raise ResourceNotFoundException(f"Recipe not found with name: {name}")


    def delete_by_cuisine(self, cuisine: str) -> int:
        deleted = self.dao.delete_by_cuisine(cuisine)

        if deleted == 0:
            raise ResourceNotFoundException(f"no recipes found for cuisine: {cuisine}")    
        return deleted


    def by_creator(self, created_by: str) -> list[RecipeResponse]:
        return[
            RecipeResponse.from_orm_model(r) for r in self.dao.find_by_created_by(created_by)
        ]  


    def complex_filter(self, cuisine: str, min_rating: float, max_time: int, is_veg: bool) -> list[RecipeResponse]:
        return [
            RecipeResponse.from_orm_model(r)
            for r in self.dao.find_complex_filter(cuisine, min_rating, max_time, is_veg)
        ]


    def top_5(self) -> list[RecipeResponse]:
        return[
            RecipeResponse.from_orm_model(r)
            for r in self.dao.find_top5_by_order_by_rating_desc()
        ]



    def latest_3(self) -> list[RecipeResponse]:
        return[
            RecipeResponse.from_orm_model(r) for r in self.dao.find_top3_by_order_by_id_desc()
        ]