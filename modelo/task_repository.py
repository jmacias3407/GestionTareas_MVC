from modelo.task import Task

class TaskRepository:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def add_task(self, title):
        if not title.strip():
            return False

        task = Task(self.next_id, title)
        self.tasks.append(task)
        self.next_id += 1

        return True

    def get_all_tasks(self):
        return self.tasks

    def update_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.toggle_status()
                return True

        return False

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                self.tasks.remove(task)
                return True

        return False
