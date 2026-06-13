from datetime import datetime

class Project:
    _next_id = 1
    
    def __init__(self, title, description, due_date, user_id):
        self.project_id = Project._next_id
        self.title = title
        self.description = description
        self._due_date = None
        self.duedate = due_date
        self.user_id = user_id
        Project._next_id += 1
    
    def __str__(self):
        return f"Project: {self.title} (Due: {self.duedate}) [ID: {self.project_id}]"
    
    def __repr__(self):
        return f"Project({self.project_id}, '{self.title}', '{self.duedate}')"
    
    @property
    def duedate(self):
        return self._due_date
    
    @duedate.setter
    def duedate(self, value):
        from datetime import datetime
        try:
            parsed_date = datetime.strptime(value, "%Y-%m-%d").date()
            today = datetime.now().date()
            if parsed_date < today:
                raise ValueError("Due date cannot be in the past")
            self._due_date = value
        except ValueError as e:
            if "does not match format" in str(e):
                raise ValueError("Invalid date format. Use YYYY-MM-DD")
            else:
                raise e
    
    def to_dict(self):
        return {
            "project_id": self.project_id,
            "title": self.title,
            "description": self.description,
            "due_date": self.duedate,
            "user_id": self.user_id
        }
    
    @classmethod
    def from_dict(cls, data):
        project = cls(data["title"], data["description"], data["due_date"], data["user_id"])
        project.project_id = data["project_id"]
        return project