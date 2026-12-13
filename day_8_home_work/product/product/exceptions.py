class ProductNotFoundException(Exception):
    def __init__(self,student_id):
        self.student_id=student_id

class ProductAlreadyExistsException(Exception):
    def __init__(self,student_id):
        self.student_id=student_id

class InvalidProductDataException(Exception):
    def __init__(self,message):
        self.message=message