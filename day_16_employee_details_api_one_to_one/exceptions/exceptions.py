class EmployeeNotFoundException(Exception):
    def __init__(self, message: str = "Employee not found"):
        self.message = message
        super().__init__(self.message)


class EmailAlreadyExistsException(Exception):
    def __init__(self, message: str = "Email already exists"):
        self.message = message
        super().__init__(self.message)


class EmployeeDetailsNotFoundException(Exception):
    def __init__(self, message: str = "Employee details not found"):
        self.message = message
        super().__init__(self.message)


class InvalidExperienceException(Exception):
    def __init__(self, message: str = "Experience must be 0 or greater"):
        self.message = message
        super().__init__(self.message)