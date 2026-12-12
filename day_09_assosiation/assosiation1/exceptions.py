class DepartmentNotFoundException(Exception):
    def __init__(self, department_id):
        self.department_id = department_id


class DepartmentAlredyExistsException(Exception):
    def __init__(self, department_name):
       self.departmen_name = department_name


class EmployeeNotFoundEXception(Exception):
    def __init__(self, employee_id):
        self.employee_id = employee_id


class InvalidEmployeeDataException(Exception):
    def __init__(self, message):
        self.message = message


class InvalidDepartmentException(Exception):
    def __init__(self, department_id):
        self.department_id = department_id
                  


