class PatientNotFoundException(Exception):
    def __init__(self, message: str = "Patient not found"):
        self.message = message
        super().__init__(self.message)


class AppointmentNotFoundException(Exception):
    def __init__(self, message: str = "Appointment not found"):
        self.message = message
        super().__init__(self.message)


class DuplicateEmailException(Exception):
    def __init__(self, message: str = "Email already exists"):
        self.message = message
        super().__init__(self.message)