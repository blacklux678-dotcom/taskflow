class GestorTareas:
    """Administra una lista de tareas en memoria."""

    def __init__(self):
        self.tareas = []
        self._siguiente_id = 1

    def agregar(self, titulo):
        self._validar_titulo(titulo)
        tarea = {"id": self._siguiente_id, "titulo": titulo, "completada": False}
        self.tareas.append(tarea)
        self._siguiente_id += 1
        return tarea

    @staticmethod
    def _validar_titulo(titulo):
        if not titulo.strip():
            raise ValueError("El título no puede estar vacío")