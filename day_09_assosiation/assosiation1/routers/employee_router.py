from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from database import get_db

from models.employee import Employee
from models.department import Department

from sqlalchemy import func
import math

from schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from exceptions import (
    EmployeeNotFoundEXception,
    InvalidEmployeeDataException,
    InvalidDepartmentException,
    DepartmentNotFoundException
)


router = APIRouter(
    prefix="/employees",
    #tags=["Employees"]
)


# =======================================
# POST - ADD EMPLOYEE
# =======================================

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=EmployeeResponse
)
def add_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):

    if employee.salary <= 0:

        raise InvalidEmployeeDataException(
            "Employee salary must be greater than zero"
        )

    department = db.query(Department).filter(
        Department.department_id == employee.department_id
    ).first()

    if department is None:

        raise InvalidDepartmentException(
            employee.department_id
        )

    new_employee = Employee(

        employee_name=employee.employee_name,
        salary=employee.salary,
        department_id=employee.department_id

    )

    db.add(new_employee)

    db.commit()

    db.refresh(new_employee)

    return new_employee


# =======================================
# GET - GET ALL EMPLOYEES
# =======================================

@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[EmployeeResponse]
)
def get_all_employees(
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).all()

    return employees


# =======================================
# GET - GET EMPLOYEE BY ID
# =======================================

@router.get(
    "/{employee_id}",
    status_code=status.HTTP_200_OK,
    response_model=EmployeeResponse
)
def get_employee_by_id(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if employee is None:

        raise EmployeeNotFoundEXception(employee_id)

    return employee


# =======================================
# PUT - UPDATE EMPLOYEE
# =======================================

@router.put(
    "/{employee_id}",
    status_code=status.HTTP_200_OK,
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if employee is None:

        raise EmployeeNotFoundEXception(employee_id)

    if employee_data.salary <= 0:

        raise InvalidEmployeeDataException(
            "Employee salary must be greater than zero"
        )

    department = db.query(Department).filter(
        Department.department_id == employee_data.department_id
    ).first()

    if department is None:

        raise InvalidDepartmentException(
            employee_data.department_id
        )

    employee.employee_name = employee_data.employee_name

    employee.salary = employee_data.salary

    employee.department_id = employee_data.department_id

    db.commit()

    db.refresh(employee)

    return employee


# =======================================
# DELETE - DELETE EMPLOYEE
# =======================================

@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_200_OK
)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if employee is None:

        raise EmployeeNotFoundEXception(employee_id)

    db.delete(employee)

    db.commit()

    return {
        "message": "Employee deleted successfully"
    }




# Retrieve All Employees Belonging to a Particular Department
@router.get("/department/{dept_id}", status_code=status.HTTP_200_OK)
def emp_in_dept(dept_id: int,
    db: Session = Depends(get_db)):
    dept_exist = db.query(Department).filter(Department.department_id == dept_id).first()
    if dept_exist is None:
        raise DepartmentNotFoundException(dept_id)
    
    employees = db.query(Employee).filter(
            Employee.department_id == dept_id
        ).all()
    return employees





#  Search Employees by Name
@router.get("/ename", status_code  = status.HTTP_200_OK)
def emp_by_name(name: str,
    db:Session = Depends(get_db)):
    employees = db.query(Employee).filter(Employee.employee_name.ilike(f"%{name}%") ).all()
    return employees





#  Retrieve Employees Within a Given Salary Range
@router.get("/salary", status_code= status.HTTP_200_OK)
def salary_between(minimum: float, maximum : float,db:Session = Depends(get_db)):
    if minimum < 0 or maximum < 0 or maximum < minimum:
        raise InvalidEmployeeDataException("invalid salary range plz check it")
    employees = db.query(Employee).filter(Employee.salary.between(minimum, maximum)).all()
    return employees





# Find the Highest-Paid Employee in the Organization

@router.get("/highest", status_code=status.HTTP_200_OK)
def highest_salary_employee(db: Session = Depends(get_db)):
    high_emp = db.query(Employee).order_by(Employee.salary.desc()).first()
    if high_emp is None:
        raise InvalidEmployeeDataException("No employee records available")
    return high_emp




# Retrieve Employees in Descending Order of Salary
@router.get("/descending", status_code=status.HTTP_200_OK)
def highest_salary_employee(db: Session = Depends(get_db)):
    emps_desc_salary = db.query(Employee).order_by(Employee.salary.desc()).all()
    return emps_desc_salary




# Update Only the Salary of an Employee
@router.patch("/updatesal/{emp_id}", status_code = status.HTTP_200_OK)
def update_salary(emp_id: int, new_salary : float, db:Session = Depends(get_db)):
    valid_emp = db.query(Employee).filter(Employee.employee_id == emp_id).first()
    if valid_emp is None:
        raise EmployeeNotFoundEXception(emp_id)
    if new_salary <= 0:
        raise InvalidEmployeeDataException("Salary is zero or negative. invalid...")
    valid_emp.salary = new_salary
    db.commit()
    db.refresh(valid_emp)
    return valid_emp




# Transfer an Employee from One Department to Another
@router.patch("/transferdept/{emp_id}", status_code=status.HTTP_200_OK)
def transefer_department(emp_id: int, new_dept_id : int, db:Session= Depends(get_db)):
    emp = db.query(Employee).filter(Employee.employee_id == emp_id).first()
    if emp is None:
        raise EmployeeNotFoundEXception(emp_id)
    dept = db.query(Department).filter(Department.department_id == new_dept_id).first()
    if dept is None:
        raise InvalidDepartmentException(new_dept_id)
    old_id = emp.department_id
    emp.department_id = new_dept_id
    db.commit()
    db.refresh(emp)
    return {
        "message": "Employee transferred successfully",
    "employee_id": emp.employee_id,
    "old_department_id": old_id,
    "new_department_id": emp.department_id
    }




#  Calculate Total Number of Employees in a Department
@router.get("/total/{dept_id}",status_code=status.HTTP_200_OK)
def total_emp_in_department(dept_id: int, db:Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.department_id == dept_id).first()
    if dept is None:
        raise InvalidDepartmentException(dept_id)    
    total = db.query(Employee).filter(Employee.department_id == dept_id).all()
    return {
        "department_id": dept_id,
        "department_name": dept.department_name,
        "total_employees": len(total)
    }




# Calculate Average Salary of Employees Department-Wise
@router.get("/average/{dept_id}",status_code=status.HTTP_200_OK)
def average_sal_by_dept(dept_id: int, db:Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.department_id == dept_id).first()
    if dept is None:
        raise InvalidDepartmentException(dept_id)  
    average = db.query(
    func.avg(Employee.salary)).filter(Employee.department_id == dept_id).scalar()
    return {
        "department_id": dept_id,
    "department_name": dept.department_name,
    "average_salary": average
}
    



# Implement Pagination for Employee Records
@router.get("/pagination", status_code=status.HTTP_200_OK)
def employee_pagination(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=5, ge=1),
    # Query() is used to define and validate query parameters.
    # default=1 means first page will be selected by default.
    # ge=1 means page value must be greater than or equal to 1.
    db: Session = Depends(get_db)
):
    # Total number of employees
    total_employees = db.query(Employee).count()

    # Calculate total available pages
    total_pages = math.ceil(total_employees / limit)

    # Calculate records to skip
    offset = (page - 1) * limit

    # Retrieve employees for the requested page
    employees = db.query(Employee).order_by(
        Employee.employee_id.asc()
    ).offset(offset).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "total_employees": total_employees,
        "total_pages": total_pages,
        "employees": employees
    }