import tkinter as tk
from tkinter import messagebox


class AppGestorTareas:
    def __init__(self, root):
        """
        Inicialización de la aplicación.
        Configura la ventana principal y crea los widgets.
        """
        self.root = root
        self.root.title("Gestor de Tareas Básico")
        self.root.geometry("400x300")  # Ancho x Alto
        self.root.resizable(False, False)  # Evita que el usuario cambie el tamaño

        # --- Diseño de la Interfaz ---

        # 1. Etiqueta de Título
        self.label_titulo = tk.Label(root, text="Mis Tareas Pendientes", font=("Arial", 14, "bold"))
        self.label_titulo.grid(row=0, column=0, columnspan=2, pady=10)

        # 2. Campo de Texto (Entry)
        self.label_input = tk.Label(root, text="Nueva Tarea:")
        self.label_input.grid(row=1, column=0, sticky="e", padx=5, pady=5)

        self.entry_tarea = tk.Entry(root, width=25)
        self.entry_tarea.grid(row=1, column=1, padx=5, pady=5)
        # Permite agregar tarea presionando "Enter"
        self.entry_tarea.bind('<Return>', lambda event: self.agregar_tarea())

        # 3. Botón Agregar
        self.btn_agregar = tk.Button(root, text="Agregar", command=self.agregar_tarea, bg="#4CAF50", fg="white")
        self.btn_agregar.grid(row=1, column=2, padx=5, pady=5)

        # 4. Lista (Listbox) para mostrar datos
        self.listbox_tareas = tk.Listbox(root, width=40, height=8)
        self.listbox_tareas.grid(row=2, column=0, columnspan=3, pady=10)

        # 5. Botón Limpiar
        self.btn_limpiar = tk.Button(root, text="Limpiar Lista", command=self.limpiar_lista, bg="#f44336", fg="white")
        self.btn_limpiar.grid(row=3, column=0, columnspan=3, pady=5)

    def agregar_tarea(self):
        """
        Función para agregar una tarea a la lista.
        Valida que el campo no esté vacío.
        """
        tarea = self.entry_tarea.get()

        if tarea:
            # Insertamos la tarea al final de la lista (tk.END)
            self.listbox_tareas.insert(tk.END, tarea)
            # Limpiamos el campo de texto para la siguiente entrada
            self.entry_tarea.delete(0, tk.END)
            self.entry_tarea.focus()  # Devuelve el foco al campo de texto
        else:
            # Mensaje de advertencia si el campo está vacío
            messagebox.showwarning("Advertencia", "Por favor, escribe una tarea antes de agregarla.")

    def limpiar_lista(self):
        """
        Función para borrar todas las tareas de la lista.
        """
        # Verificamos si hay tareas antes de borrar
        if self.listbox_tareas.size() > 0:
            respuesta = messagebox.askyesno("Confirmar", "¿Estás seguro de borrar todas las tareas?")
            if respuesta:
                # Borra desde el índice 0 hasta el final
                self.listbox_tareas.delete(0, tk.END)
        else:
            messagebox.showinfo("Info", "La lista ya está vacía.")


if __name__ == "__main__":
    # Punto de entrada del programa
    root = tk.Tk()
    app = AppGestorTareas(root)
    root.mainloop()  # Inicia el bucle de eventos (espera interacción del usuario)