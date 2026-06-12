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
        self.tasks = []
        Project._next_id += 1

    def __str__(self):
        return f"Project_Title: {self.title}, Due_Date: {self.duedate}"
    
    def __repr__(self):
        return f"Project({self.title}, {self.description}, {self.duedate}, {self.user_id})"
    
    def add_task(self, task):
        return self.tasks.append(task)
    
    def list_tasks(self):
        return self.tasks
    
    def get_completion_status(self):
        if not self.tasks:
            print("No tasks")
            return 0
        
        count = 0
        total_tasks = len(self.tasks)

        for task in self.tasks:
            if task.status == "done":
                count += 1
        
        percentage_done = (count / total_tasks) * 100
        return percentage_done
    
    @property
    def duedate(self):
        return self._due_date
    
    @duedate.setter
    def duedate(self, value):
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
            "user_id": self.user_id,
            "tasks": [task.task_id for task in self.tasks]
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(data["title"], data["description"], data["due_date"], data["user_id"])
        project.project_id = data["project_id"]
        project.tasks = []
        return project