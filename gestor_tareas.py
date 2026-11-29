class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.siguiente_id = 1

    def agregar(self, titulo):
        if not titulo.strip():
            raise ValueError("El título no puede estar vacío")
        tarea = {"id": self.siguiente_id, "titulo": titulo, "completada": False}
        self.tareas.append(tarea)
        self.siguiente_id += 1
        return tarea