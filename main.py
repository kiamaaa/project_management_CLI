import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_io import save_data, load_data

users = []
projects = []
tasks = []

def initialize_app():
    global users, projects, tasks
    loaded_users, loaded_projects, loaded_tasks, next_ids = load_data()
    
    if loaded_users is not None:
        users = loaded_users
        projects = loaded_projects
        tasks = loaded_tasks
        
        if next_ids:
            User._next_id = next_ids.get("user", 1)
            Project._next_id = next_ids.get("project", 1)
            Task._next_id = next_ids.get("task", 1)

def save_all():
    next_ids = {
        "user": User._next_id,
        "project": Project._next_id,
        "task": Task._next_id
    }
    save_data(users, projects, tasks, next_ids)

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
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # add-user
    parser_add_user = subparsers.add_parser("add-user", help="Add a new user")
    parser_add_user.add_argument("--name", required=True, help="User name")
    parser_add_user.add_argument("--email", required=True, help="User email")
    
    # list-users
    parser_list_users = subparsers.add_parser("list-users", help="List all users")
    
    # add-project
    parser_add_project = subparsers.add_parser("add-project", help="Add a new project")
    parser_add_project.add_argument("--user", required=True, help="User name")
    parser_add_project.add_argument("--title", required=True, help="Project title")
    parser_add_project.add_argument("--description", required=True, help="Project description")
    parser_add_project.add_argument("--due-date", required=True, help="Due date (YYYY-MM-DD)")
    
    # list-projects
    parser_list_projects = subparsers.add_parser("list-projects", help="List projects for a user")
    parser_list_projects.add_argument("--user", required=True, help="User name")
    
    # add-task
    parser_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    parser_add_task.add_argument("--project", required=True, help="Project title")
    parser_add_task.add_argument("--title", required=True, help="Task title")
    parser_add_task.add_argument("--assigned-to", help="User name to assign task to")
    
    # list-tasks
    parser_list_tasks = subparsers.add_parser("list-tasks", help="List tasks for a project")
    parser_list_tasks.add_argument("--project", required=True, help="Project title")
    
    # complete-task
    parser_complete = subparsers.add_parser("complete-task", help="Mark a task as complete")
    parser_complete.add_argument("--task-id", type=int, required=True, help="Task ID")
    
    args = parser.parse_args()
    
    if args.command == "add-user":
        user = find_user_by_name(args.name)
        if user:
            print(f"User '{args.name}' already exists")
        else:
            new_user = User(args.name, args.email)
            users.append(new_user)
            save_all()
            print(f"User '{args.name}' added with ID {new_user.user_id}")
    
    elif args.command == "list-users":
        if not users:
            print("No users found")
        else:
            for user in users:
                print(user)
    
    elif args.command == "add-project":
        user = find_user_by_name(args.user)
        if not user:
            print(f"User '{args.user}' not found")
        else:
            new_project = Project(args.title, args.description, args.due_date, user.user_id)
            projects.append(new_project)
            user.add_project(new_project)
            save_all()
            print(f"Project '{args.title}' added with ID {new_project.project_id}")
    
    elif args.command == "list-projects":
        user = find_user_by_name(args.user)
        if not user:
            print(f"User '{args.user}' not found")
        else:
            projects_list = user.list_projects()
            if not projects_list:
                print(f"No projects for user '{args.user}'")
            else:
                for project in projects_list:
                    print(project)
    
    elif args.command == "add-task":
        project = find_project_by_title(args.project)
        if not project:
            print(f"Project '{args.project}' not found")
        else:
            assigned_to = None
            if args.assigned_to:
                user = find_user_by_name(args.assigned_to)
                if user:
                    assigned_to = user.user_id
                else:
                    print(f"User '{args.assigned_to}' not found, task will be unassigned")
            
            new_task = Task(args.title, assigned_to)
            tasks.append(new_task)
            project.add_task(new_task)
            save_all()
            print(f"Task '{args.title}' added to project '{args.project}' with ID {new_task.task_id}")
    
    elif args.command == "list-tasks":
        project = find_project_by_title(args.project)
        if not project:
            print(f"Project '{args.project}' not found")
        else:
            tasks_list = project.list_tasks()
            if not tasks_list:
                print(f"No tasks for project '{args.project}'")
            else:
                for task in tasks_list:
                    print(task)
    
    elif args.command == "complete-task":
        task = find_task_by_id(args.task_id)
        if not task:
            print(f"Task with ID {args.task_id} not found")
        else:
            task.mark_complete()
            save_all()
            print(f"Task '{task.title}' marked as complete")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()