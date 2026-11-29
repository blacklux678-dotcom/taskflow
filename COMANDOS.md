# Guía de comandos (no es necesario subirla)

## 1. Crear el repo en GitHub y subir la base
```bash
cd taskflow
git init -b main
git add .
git commit -m "chore: estructura inicial del proyecto"
git remote add origin https://github.com/TU_USUARIO/taskflow.git
git push -u origin main
```

## 2. Ciclo TDD (hacerlo frente a la cámara)
```bash
# RED: escribir tests/test_tareas.py y ver que falla
pytest
git add . && git commit -m "test: agrega pruebas de agregar tarea (RED)"

# GREEN: escribir gestor_tareas.py con lo mínimo
pytest
git add . && git commit -m "feat: implementa agregar tarea (GREEN)"

# REFACTOR
pytest
git add . && git commit -m "refactor: usa dataclass Tarea"
git push
```
Repitan con: completar tarea y eliminar tarea.

## 3. Trabajo en pareja con ramas (opcional, suma evidencia)
```bash
git checkout -b feature/completar-tarea
# ... ciclo TDD ...
git push -u origin feature/completar-tarea
# Abrir Pull Request en GitHub, esperar el check verde y hacer merge
```
