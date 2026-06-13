import json
import os
from models.user import User
from models.project import Project
from models.task import Task
from models.task_assignment import TaskAssignment

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "project_data.json")

def save_data(users, projects, tasks, assignments, next_ids):
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    
    users_data = [user.to_dict() for user in users]
    projects_data = [project.to_dict() for project in projects]
    tasks_data = [task.to_dict() for task in tasks]
    assignments_data = [a.to_dict() for a in assignments]
    
    all_data = {
        "users": users_data,
        "projects": projects_data,
        "tasks": tasks_data,
        "assignments": assignments_data,
        "next_ids": next_ids
    }
    
    with open(DATA_FILE, "w") as f:
        json.dump(all_data, f, indent=4)

def load_data():
    if not os.path.exists(DATA_FILE):
        return None, None, None, None, None
    
    with open(DATA_FILE, "r") as f:
        all_data = json.load(f)
    
    users = [User.from_dict(u) for u in all_data.get("users", [])]
    projects = [Project.from_dict(p) for p in all_data.get("projects", [])]
    tasks = [Task.from_dict(t) for t in all_data.get("tasks", [])]
    assignments = [TaskAssignment.from_dict(a) for a in all_data.get("assignments", [])]
    
    user_dict = {u.user_id: u for u in users}
    for project in projects:
        if project.user_id in user_dict:
            user_dict[project.user_id].projects.append(project)
    
    next_ids = all_data.get("next_ids", {})
    
    return users, projects, tasks, assignments, next_ids