class PersonNotFoundException(Exception):
    def __init__(self, person_id):
        self.person_id = person_id


class PersonAlreadyExistsException(Exception):
    def __init__(self, email):
        self.email = email


class ProfileNotFoundException(Exception):
    def __init__(self, profile_id):
        self.profile_id = profile_id


class ProfileAlreadyExistsException(Exception):
    def __init__(self, person_id):
        self.person_id = person_id


class InvalidPersonDataException(Exception):
    def __init__(self, message):
        self.message = message


class InvalidProfileDataException(Exception):
    def __init__(self, message):
        self.message = message