import tkinter as tk
from tkinter import messagebox, ttk
from services.task_service import TaskService


class AppWindow(tk.Tk):
    def __init__(self, service: TaskService) -> None:
        super().__init__()
        self.service = service

        self.title("Gestión de Tareas - Tkinter POO")
        self.geometry("650x420")

        self._create_form()
        self._create_table()
        self.refresh_table()

    def _create_form(self) -> None:
        form_frame = tk.Frame(self, padx=10, pady=10)
        form_frame.pack(fill="x")

        tk.Label(form_frame, text="Título:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.entry_titulo = tk.Entry(form_frame, width=35)
        self.entry_titulo.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Descripción:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.entry_descripcion = tk.Entry(form_frame, width=35)
        self.entry_descripcion.grid(row=1, column=1, padx=5, pady=5)

        self.btn_crear = tk.Button(form_frame, text="Crear registro", command=self.on_create_task)
        self.btn_crear.grid(row=2, column=1, sticky="w", padx=5, pady=8)

    def _create_table(self) -> None:
        table_frame = tk.Frame(self, padx=10, pady=5)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "titulo", "descripcion")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")

        self.tree.heading("id", text="ID")
        self.tree.heading("titulo", text="Título")
        self.tree.heading("descripcion", text="Descripción")

        self.tree.column("id", width=220, anchor="w")
        self.tree.column("titulo", width=150, anchor="w")
        self.tree.column("descripcion", width=240, anchor="w")

        self.tree.pack(fill="both", expand=True)

    def refresh_table(self) -> None:
        for item in self.tree.get_children():
            self.tree.delete(item)

        tasks = self.service.find_all()
        for task in tasks:
            self.tree.insert("", "end", values=(str(task.uuid), task.titulo, task.descripcion))

    def on_create_task(self) -> None:
        titulo = self.entry_titulo.get().strip()
        descripcion = self.entry_descripcion.get().strip()

        if not titulo or not descripcion:
            messagebox.showwarning("Campos incompletos", "Por favor completa título y descripción.")
            return

        self.service.create_one(titulo=titulo, descripcion=descripcion)
        self.refresh_table()

        self.entry_titulo.delete(0, "end")
        self.entry_descripcion.delete(0, "end")
        self.entry_titulo.focus()