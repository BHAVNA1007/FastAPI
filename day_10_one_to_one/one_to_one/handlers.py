from fastapi import Request
from fastapi.responses import JSONResponse

from exceptions import (
    PersonNotFoundException,
    PersonAlreadyExistsException,
    ProfileNotFoundException,
    ProfileAlreadyExistsException,
    InvalidPersonDataException,
    InvalidProfileDataException
)


def person_not_found_handler(
    request: Request,
    exc: PersonNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": f"Person with ID '{exc.person_id}' not found"
        }
    )


def person_already_exists_handler(
    request: Request,
    exc: PersonAlreadyExistsException
):
    return JSONResponse(
        status_code=409,
        content={
            "detail": f"Person with email '{exc.email}' already exists"
        }
    )


def profile_not_found_handler(
    request: Request,
    exc: ProfileNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": f"Profile with ID '{exc.profile_id}' not found"
        }
    )


def profile_already_exists_handler(
    request: Request,
    exc: ProfileAlreadyExistsException
):
    return JSONResponse(
        status_code=409,
        content={
            "detail": f"Profile already exists for Person ID '{exc.person_id}'"
        }
    )


def invalid_person_data_handler(
    request: Request,
    exc: InvalidPersonDataException
):
    return JSONResponse(
        status_code=400,
        content={
            "detail": exc.message
        }
    )


def invalid_profile_data_handler(
    request: Request,
    exc: InvalidProfileDataException
):
    return JSONResponse(
        status_code=400,
        content={
            "detail": exc.message
        }
    )


def global_exception_handler(
    request: Request,
    exc: Exception
):
    print("Unexpected Error:", repr(exc))

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal Server Error"
        }
    )