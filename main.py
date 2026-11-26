from repositories.task_repository import TaskRepository
from services.task_service import TaskService
from ui.app_window import AppWindow


def main() -> None:
    repository = TaskRepository()
    service = TaskService(repository=repository)
    app = AppWindow(service=service)
    app.mainloop()


if __name__ == "__main__":
    main()