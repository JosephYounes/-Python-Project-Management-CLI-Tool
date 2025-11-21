class Task:
    def __init__(self, title, assigned_to, project, status="pending"):
        self.title = title
        self.assigned_to = assigned_to
        self.project = project
        self.status = status

    def complete(self):
        self.status = "complete"

    def to_dict(self):
        return {
            "title": self.title,
            "assigned_to": self.assigned_to,
            "project": self.project,
            "status": self.status
        }
