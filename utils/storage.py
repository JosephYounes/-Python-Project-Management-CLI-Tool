import json
import os

class Storage:
    def __init__(self):
        self.user_file = "data/users.json"
        self.project_file = "data/projects.json"
        self.task_file = "data/tasks.json"

        # Ensure files exist
        for f in [self.user_file, self.project_file, self.task_file]:
            if not os.path.exists(f):
                with open(f, "w") as file:
                    json.dump([], file)

    def _load(self, path):
        with open(path, "r") as f:
            return json.load(f)

    def _save(self, path, data):
        with open(path, "w") as f:
            json.dump(data, f, indent=4)

    # -----------------------
    # USERS
    # -----------------------
    def save_user(self, user):
        users = self._load(self.user_file)
        users.append(user.to_dict())
        self._save(self.user_file, users)

    def load_users(self):
        return self._load(self.user_file)

    # -----------------------
    # PROJECTS
    # -----------------------
    def save_project(self, project):
        projects = self._load(self.project_file)
        projects.append(project.to_dict())
        self._save(self.project_file, projects)

    # -----------------------
    # TASKS
    # -----------------------
    def save_task(self, task):
        tasks = self._load(self.task_file)
        tasks.append(task.to_dict())
        self._save(self.task_file, tasks)

    def mark_task_complete(self, title):
        tasks = self._load(self.task_file)
        updated = False

        for t in tasks:
            if t["title"] == title:
                t["status"] = "complete"
                updated = True

        if updated:
            self._save(self.task_file, tasks)

        return updated
