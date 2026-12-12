class TaskView:

    def show_menu(self):
        print("\n===== GESTIÓN DE TAREAS =====")
        print("1. Registrar tarea")
        print("2. Consultar tareas")
        print("3. Cambiar estado de tarea")
        print("4. Eliminar tarea")
        print("5. Salir")

    def get_title(self):
        return input("Ingrese el nombre de la tarea: ")

    def get_task_id(self):
        return input("Ingrese el ID de la tarea: ")

    def show_tasks(self, tasks):
        print("\n===== LISTA DE TAREAS =====")

        if not tasks:
            print("No hay tareas registradas.")
            return

        for task in tasks:
            print(f"ID: {task.id} | "
                  f"Tarea: {task.title} | "
                  f"Estado: {task.status}")

    def show_message(self, message):
        print(message)
