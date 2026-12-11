class EmployeeNotFoundException(Exception):

    """Exception raised when a student is not found in the database."""

    def __init__(self, employee_id):
        self.employee_id = employee_id

class EmployeeAlreadyExistsException(Exception):

    def __init__(self, employee_id):
        self.employee_id = employee_id

class InvalidEmployeeDataException(Exception):

    def __init__(self, message):
        self.message = message                