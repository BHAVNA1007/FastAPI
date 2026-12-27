class StudentNotFoundException(Exception):
    def __init__(self, message: str = "Student not found"):
        self.message = message
        super().__init__(self.message)


class EmailAlreadyExistsException(Exception):
    def __init__(self, message: str = "Email already exists"):
        self.message = message
        super().__init__(self.message)


class AddressNotFoundException(Exception):
    def __init__(self, message: str = "Address not found"):
        self.message = message
        super().__init__(self.message)


class InvalidAgeException(Exception):
    def __init__(self, message: str = "Age must be 16 or above"):
        self.message = message
        super().__init__(self.message)