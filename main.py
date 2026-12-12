from modelo.task_repository import TaskRepository
from vista.task_view import TaskView
from controlador.task_controller import TaskController


def main():
    repository = TaskRepository()
    view = TaskView()
    controller = TaskController(repository, view)

    controller.run()

if __name__ == "__main__":
    main()
