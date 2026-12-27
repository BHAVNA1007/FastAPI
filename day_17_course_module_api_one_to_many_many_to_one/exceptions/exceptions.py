class CourseNotFoundException(Exception):
    def __init__(self, message: str = "Course not found"):
        self.message = message
        super().__init__(self.message)


class ModuleNotFoundException(Exception):
    def __init__(self, message: str = "Module not found"):
        self.message = message
        super().__init__(self.message)


class DuplicateModuleTitleException(Exception):
    def __init__(self, message: str = "Module title already exists in this course"):
        self.message = message
        super().__init__(self.message)


class InvalidDurationException(Exception):
    def __init__(self, message: str = "Duration must be at least 1 hour"):
        self.message = message
        super().__init__(self.message)