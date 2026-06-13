class Task:
    _next_id = 1
    
    def __init__(self, title):
        self.task_id = Task._next_id
        self.title = title
        self._status = "pending"
        Task._next_id += 1
    
    @property
    def status(self):
        return self._status
    
    @status.setter
    def status(self, value):
        if value in ["pending", "in-progress", "done"]:
            self._status = value
        else:
            raise ValueError("Status must be pending, in-progress or done")
    
    def mark_complete(self):
        self.status = "done"
    
    def __str__(self):
        return f"Task: {self.title} [{self.status}] (ID: {self.task_id})"
    
    def __repr__(self):
        return f"Task({self.task_id}, '{self.title}', '{self.status}')"
    
    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "status": self.status
        }
    
    @classmethod
    def from_dict(cls, data):
        task = cls(data["title"])
        task.task_id = data["task_id"]
        task.status = data["status"]
        return task