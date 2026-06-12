class Task:
    _next_id = 1
    
    def __init__(self, title, assigned_to=None):
        self.task_id = Task._next_id
        self.title = title
        self.assigned_to = assigned_to
        self._status = "pending"
        Task._next_id += 1

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value == "pending" or value == "in-progress" or value == "done":
            self._status = value
        else:
            raise ValueError("Status must be pending, in-progress or done")
     
    def mark_complete(self):
        self.status = "done"

    def __str__(self):
        return f"Task_title: {self.title}, Task status: {self.status}, Task ID: {self.task_id}, Assigned to: {self.assigned_to}"   

    def __repr__(self):
        return f"Task({self.task_id}, '{self.title}', {self.assigned_to})"

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    @classmethod
    def from_dict(cls, data):
        task = cls(data["title"], data["assigned_to"])
        task.task_id = data["task_id"]
        task.status = data["status"]
        return task