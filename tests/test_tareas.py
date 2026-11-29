import pytest
from gestor_tareas import GestorTareas


def test_agregar_tarea_con_titulo():
    gestor = GestorTareas()
    tarea = gestor.agregar("Estudiar XP")
    assert tarea["titulo"] == "Estudiar XP"
    assert tarea["completada"] is False
    assert tarea["id"] == 1


def test_ids_autoincrementales():
    gestor = GestorTareas()
    primera = gestor.agregar("Tarea 1")
    segunda = gestor.agregar("Tarea 2")
    assert segunda["id"] == primera["id"] + 1


@pytest.mark.parametrize("titulo", ["", "   ", "\t", "\n"])
def test_titulo_vacio_lanza_error(titulo):
    gestor = GestorTareas()
    with pytest.raises(ValueError):
        gestor.agregar(titulo)

def test_completar_tarea():
    gestor = GestorTareas()
    tarea = gestor.agregar("Estudiar XP")
    resultado = gestor.completar(tarea["id"])
    assert resultado["completada"] is True


def test_completar_tarea_inexistente_lanza_error():
    gestor = GestorTareas()
    with pytest.raises(ValueError):
        gestor.completar(99)