import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import Storage

storage = Storage()

def add_user(args):
    user = User(name=args.name, email=args.email)
    storage.save_user(user)
    print(f"✅ User '{args.name}' created.")

def list_users(args):
    users = storage.load_users()
    if not users:
        print("No users found.")
        return

    for u in users:
        print(f"- {u['name']} ({u['email']})")

def add_project(args):
    project = Project(
        title=args.title,
        description=args.description or "",
        due_date=args.due_date or "",
        user=args.user
    )
    storage.save_project(project)
    print(f"📌 Project '{args.title}' added to user '{args.user}'.")

def add_task(args):
    task = Task(
        title=args.title,
        assigned_to=args.assigned_to,
        project=args.project
    )
    storage.save_task(task)
    print(f"📝 Task '{args.title}' added to project '{args.project}'.")

def complete_task(args):
    updated = storage.mark_task_complete(args.title)
    if updated:
        print(f"✔️ Task '{args.title}' completed.")
    else:
        print("❌ Task not found.")

# -------------------------------
# CLI CONFIGURATION
# -------------------------------
parser = argparse.ArgumentParser(description="Project Management CLI Tool")
subparsers = parser.add_subparsers()

# add-user
user_parser = subparsers.add_parser("add-user")
user_parser.add_argument("--name", required=True)
user_parser.add_argument("--email", required=True)
user_parser.set_defaults(func=add_user)

# list-users
list_users_parser = subparsers.add_parser("list-users")
list_users_parser.set_defaults(func=list_users)

# add-project
project_parser = subparsers.add_parser("add-project")
project_parser.add_argument("--user", required=True)
project_parser.add_argument("--title", required=True)
project_parser.add_argument("--description", required=False)
project_parser.add_argument("--due-date", required=False)
project_parser.set_defaults(func=add_project)

# add-task
task_parser = subparsers.add_parser("add-task")
task_parser.add_argument("--project", required=True)
task_parser.add_argument("--title", required=True)
task_parser.add_argument("--assigned-to", required=True)
task_parser.set_defaults(func=add_task)

# complete-task
complete_parser = subparsers.add_parser("complete-task")
complete_parser.add_argument("--title", required=True)
complete_parser.set_defaults(func=complete_task)

# Run CLI
args = parser.parse_args()
if hasattr(args, "func"):
    args.func(args)
else:
    parser.print_help()
