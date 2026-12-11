from fastapi import APIRouter

router = APIRouter(prefix="/students")
@router.get("/")
def get_students():
    return {
        "message": "display all students"
    }

@router.post("/")
def create_student():
    return{
        "message": "student added"
    }


@router.get("/{id}")
def get_student(id: int):
    return {
        "message": f"student id is {id}"
    }