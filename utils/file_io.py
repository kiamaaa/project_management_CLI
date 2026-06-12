import json
import os
from models.user import User
from models.project import Project
from models.task import Task

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "project_data.json")

def save_data(users, projects, tasks, next_ids):
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    
    users_data = [user.to_dict() for user in users]
    projects_data = [project.to_dict() for project in projects]
    tasks_data = [task.to_dict() for task in tasks]
    
    all_data = {
        "users": users_data,
        "projects": projects_data,
        "tasks": tasks_data,
        "next_ids": next_ids
    }
    
    with open(DATA_FILE, "w") as f:
        json.dump(all_data, f, indent=4)

def load_data():
    if not os.path.exists(DATA_FILE):
        return None, None, None, None
    
    with open(DATA_FILE, "r") as f:
        all_data = json.load(f)
    
    users = [User.from_dict(user_data) for user_data in all_data["users"]]
    projects = [Project.from_dict(project_data) for project_data in all_data["projects"]]
    tasks = [Task.from_dict(task_data) for task_data in all_data["tasks"]]
    
    user_dict = {user.user_id: user for user in users}
    for project in projects:
        if project.user_id in user_dict:
            user_dict[project.user_id].projects.append(project)
    
    for project in projects:
        for task in tasks:
            if task.task_id in project.to_dict()["tasks"]:
                project.tasks.append(task)
    
    next_ids = all_data.get("next_ids", {})
    
    return users, projects, tasks, next_ids