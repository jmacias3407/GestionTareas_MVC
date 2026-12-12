class TaskController:

    def __init__(self, repository, view):
        self.repository = repository
        self.view = view

    def run(self):
        while True:
            self.view.show_menu()
            option = input("Seleccione una opción: ")

            if option == "1":
                self.create_task()

            elif option == "2":
                self.view.show_tasks(
                    self.repository.get_all_tasks()
                )

            elif option == "3":
                self.update_task()

            elif option == "4":
                self.delete_task()

            elif option == "5":
                self.view.show_message("Hasta pronto.")
                break

            else:
                self.view.show_message("Opción no válida.")

    def create_task(self):
        title = self.view.get_title()

        if self.repository.add_task(title):
            self.view.show_message("Tarea registrada correctamente.")
        else:
            self.view.show_message("El nombre no puede estar vacío.")

    def update_task(self):
        task_id = self.get_valid_id()

        if task_id is None:
            return

        if self.repository.update_task(task_id):
            self.view.show_message("Estado actualizado correctamente.")
        else:
            self.view.show_message("No se encontró la tarea.")

    def delete_task(self):
        task_id = self.get_valid_id()

        if task_id is None:
            return

        if self.repository.delete_task(task_id):
            self.view.show_message("Tarea eliminada correctamente.")
        else:
            self.view.show_message("No se encontró la tarea.")

    def get_valid_id(self):
        try:
            return int(self.view.get_task_id())
        except ValueError:
            self.view.show_message("Debe ingresar un ID numérico.")
            return None
