class TaskAssignment:
    _next_id = 1
    all_assignments = []
    
    def __init__(self, task_id, project_id, user_id=None):
        self.assignment_id = TaskAssignment._next_id
        self.task_id = task_id
        self.project_id = project_id
        self.user_id = user_id
        self.completed = False
        TaskAssignment._next_id += 1
        TaskAssignment.all_assignments.append(self)
    
    def mark_complete(self):
        self.completed = True
    
    def to_dict(self):
        return {
            "assignment_id": self.assignment_id,
            "task_id": self.task_id,
            "project_id": self.project_id,
            "user_id": self.user_id,
            "completed": self.completed
        }
    
    @classmethod
    def from_dict(cls, data):
        assignment = cls(data["task_id"], data["project_id"], data["user_id"])
        assignment.assignment_id = data["assignment_id"]
        assignment.completed = data["completed"]
        return assignment
    
    @classmethod
    def add_task_to_project(cls, task, project, user=None):
        user_id = user.user_id if user else None
        return cls(task.task_id, project.project_id, user_id)
    
    @classmethod
    def get_tasks_by_project(cls, project):
        assignments = [a for a in cls.all_assignments if a.project_id == project.project_id]
        return assignments
    
    @classmethod
    def get_projects_by_task(cls, task):
        assignments = [a for a in cls.all_assignments if a.task_id == task.task_id]
        return assignments
    
    @classmethod
    def get_completion_status_by_project(cls, project):
        assignments = cls.get_tasks_by_project(project)
        if not assignments:
            return 0
        total = len(assignments)
        completed = sum(1 for a in assignments if a.completed)
        return (completed / total) * 100
    
    @classmethod
    def complete_task_in_project(cls, task, project):
        for a in cls.all_assignments:
            if a.task_id == task.task_id and a.project_id == project.project_id:
                a.mark_complete()
                return True
        return False