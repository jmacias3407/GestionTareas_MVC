class Task:
    def __init__(self, task_id, title):
        self.id = task_id
        self.title = title
        self.status = "Pendiente"

    def toggle_status(self):
        if self.status == "Pendiente":
            self.status = "Completada"
        else:
            self.status = "Pendiente"
