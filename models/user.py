from models.person import Person

class User(Person):
    _next_id = 1
    all_users = []
    
    def __init__(self, name, email):
        super().__init__(name, email)
        self.user_id = User._next_id
        self.projects = []
        User._next_id += 1
    
    def __str__(self):
        return f"User name: {self.name} User email: {self.email} User id: {self.user_id}"
    
    def __repr__(self):
        return f"User({self.user_id}, {self.name}, {self.email}, {self.projects})"
    
    def add_project(self, project):
        if project not in self.projects:
            self.projects.append(project)
    
    def list_projects(self):
        return self.projects
    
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