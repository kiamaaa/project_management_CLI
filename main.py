import argparse
from models.user import User
from models.project import Project
from models.task import Task
from models.task_assignment import TaskAssignment
from utils.file_io import save_data, load_data

users = []
projects = []
tasks = []
assignments = []

def initialize_app():
    global users, projects, tasks, assignments
    loaded_users, loaded_projects, loaded_tasks, loaded_assignments, next_ids = load_data()
    
    if loaded_users is not None:
        users = loaded_users
        projects = loaded_projects
        tasks = loaded_tasks
        assignments = loaded_assignments
        TaskAssignment.all_assignments = assignments
        
        if next_ids:
            User._next_id = next_ids.get("user", 1)
            Project._next_id = next_ids.get("project", 1)
            Task._next_id = next_ids.get("task", 1)
            TaskAssignment._next_id = next_ids.get("assignment", 1)

def save_all():
    next_ids = {
        "user": User._next_id,
        "project": Project._next_id,
        "task": Task._next_id,
        "assignment": TaskAssignment._next_id
    }
    save_data(users, projects, tasks, assignments, next_ids)

def find_user_by_name(name):
    for user in users:
        if user.name.lower() == name.lower():
            return user
    return None

def find_project_by_title(title):
    for project in projects:
        if project.title.lower() == title.lower():
            return project
    return None

def find_task_by_id(task_id):
    for task in tasks:
        if task.task_id == task_id:
            return task
    return None

def main():
    initialize_app()
    
    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command")
    

    p = subparsers.add_parser("add-user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", required=True)
    
    
    subparsers.add_parser("list-users")
    
    
    p = subparsers.add_parser("add-project")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", required=True)
    p.add_argument("--due-date", required=True)
    
    
    p = subparsers.add_parser("list-projects")
    p.add_argument("--user", required=True)

    
    p = subparsers.add_parser("add-task")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--assigned-to", help="User name")
    
    
    p = subparsers.add_parser("list-tasks")
    p.add_argument("--project", required=True)
  
    p = subparsers.add_parser("complete-task")
    p.add_argument("--task-id", type=int, required=True)
    p.add_argument("--project", required=True)
    
    args = parser.parse_args()
    
    if args.command == "add-user":
        if find_user_by_name(args.name):
            print(f"User '{args.name}' already exists")
        else:
            u = User(args.name, args.email)
            users.append(u)
            save_all()
            print(f"User '{args.name}' added with ID {u.user_id}")
    
    elif args.command == "list-users":
        if not users:
            print("No users")
        else:
            for u in users:
                print(u)
    
    elif args.command == "add-project":
        user = find_user_by_name(args.user)
        if not user:
            print(f"User '{args.user}' not found")
        else:
            p = Project(args.title, args.description, args.due_date, user.user_id)
            projects.append(p)
            user.add_project(p)
            save_all()
            print(f"Project '{args.title}' added with ID {p.project_id}")
    
    elif args.command == "list-projects":
        user = find_user_by_name(args.user)
        if not user:
            print(f"User '{args.user}' not found")
        else:
            for p in user.list_projects():
                print(p)
    
    elif args.command == "add-task":
        project = find_project_by_title(args.project)
        if not project:
            print(f"Project '{args.project}' not found")
        else:
            task = Task(args.title)
            tasks.append(task)
            user = None
            if args.assigned_to:
                user = find_user_by_name(args.assigned_to)
            TaskAssignment.add_task_to_project(task, project, user)
            save_all()
            print(f"Task '{args.title}' added with ID {task.task_id}")
    
    elif args.command == "list-tasks":
        project = find_project_by_title(args.project)
        if not project:
            print(f"Project '{args.project}' not found")
        else:
            assigns = TaskAssignment.get_tasks_by_project(project)
            if not assigns:
                print(f"No tasks for project '{args.project}'")
            else:
                for a in assigns:
                    task = find_task_by_id(a.task_id)
                    if task:
                        status = "done" if a.completed else task.status
                        print(f"Task: {task.title} [{status}] (Assigned to: {a.user_id})")
    
    elif args.command == "complete-task":
        task = find_task_by_id(args.task_id)
        if not task:
            print(f"Task ID {args.task_id} not found")
        else:
            project = find_project_by_title(args.project)
            if not project:
                print(f"Project '{args.project}' not found")
            else:
                if TaskAssignment.complete_task_in_project(task, project):
                    save_all()
                    print(f"Task '{task.title}' marked complete in '{project.title}'")
                else:
                    print(f"Task not found in project '{args.project}'")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()