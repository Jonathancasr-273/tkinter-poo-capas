from models.task import Task


class TaskRepository:
    _tasks: list[Task] = [
        Task("Estudiar POO", "Repasar clases, repositorios y servicios en Python"),
        Task("Hacer práctica Tkinter", "Probar tabla Treeview y formulario"),
    ]

    def find_all(self) -> list[Task]:
        return self._tasks

    def create_one(self, task: Task) -> None:
        self._tasks.append(task)