class Person:
    def __init__(self, name, email):
        self.name = name
        self._email = None
        self.email = email
    
    def __str__(self):
        return f"Name: {self.name}, Email: {self.email}"
    
    def __repr__(self):
        return f"Person('{self.name}', '{self.email}')"
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email")
        self._email = value