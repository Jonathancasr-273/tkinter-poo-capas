from models.task import Task
from repositories.task_repository import TaskRepository


class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def find_all(self) -> list[Task]:
        return self.repository.find_all()

    def create_one(self, titulo: str, descripcion: str) -> None:
        task = Task(titulo=titulo, descripcion=descripcion)
        self.repository.create_one(task)