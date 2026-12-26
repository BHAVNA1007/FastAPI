from pydantic import BaseModel, ConfigDict, Field

class RecipeCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    cuisine: str = Field(..., min_length=1, max_length=80)
    difficulty: str = Field(..., pattern="^(Easy|Medium|Hard)$")
    prepTime: int = Field(..., gt = 0)
    vegetarian: bool 
    rating: float = Field(..., ge=0.0, le=5.0)
    createdBy: str = Field(..., min_length=1, max_length=100)



class RecipeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : int
    name : str
    cuisine : str
    difficulty : str
    prepTime: int
    vegetarian: bool
    rating: float
    createdBy: str


   # app/schemas/recipe.py
    @classmethod
    def from_orm_model(cls, obj: object) -> "RecipeResponse":
        return cls(
            id=obj.id,
            name=obj.name,
            cuisine=obj.cuisine,
            difficulty=obj.difficulty,
            prepTime=obj.prep_time,
            vegetarian=obj.vegetarian,
            rating=obj.rating,
            createdBy=obj.created_by,
        )
