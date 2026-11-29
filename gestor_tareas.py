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

    def completar(self, id_tarea):
        tarea = self._buscar(id_tarea)
        tarea["completada"] = True
        return tarea

    def _buscar(self, id_tarea):
        for tarea in self.tareas:
            if tarea["id"] == id_tarea:
                return tarea
        raise ValueError(f"No existe la tarea con id {id_tarea}")

    @staticmethod
    def _validar_titulo(titulo):
        if not titulo.strip():
            raise ValueError("El título no puede estar vacío")