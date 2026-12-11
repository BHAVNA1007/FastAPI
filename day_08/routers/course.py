from fastapi import APIRouter

router = APIRouter(prefix="/course")

@router.get("/")
def get_courses():
    return{
        "message": "list of courses"
    }


@router.post("/")
def post_courses():
    return{
        "message": "course added"
    }