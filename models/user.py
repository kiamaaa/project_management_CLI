class User:
    _next_id = 1
    all_users = []  
    
    def __init__(self, name, email):
        self.user_id = User._next_id
        self.name = name
        self._email = None          
        self.email = email          
        self.projects = []
        User._next_id += 1
        
    def __str__(self):
        return f"User name: {self.name} User email: {self.email} User id: {self.user_id}"
    
    def __repr__(self):
        return f"User({self.user_id}, {self.name}, {self.email}, {self.projects})"
    
    def add_project(self, project):
        self.projects.append(project)
    
    def list_projects(self):
        return self.projects
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email")
        self._email = value

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "projects": [project.project_id for project in self.projects]
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data["email"])
        user.user_id = data["user_id"]
        user.projects = []
        return user