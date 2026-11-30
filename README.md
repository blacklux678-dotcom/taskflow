# TaskFlow

Gestor de tareas en memoria para estudiantes, desarrollado con **Extreme Programming (XP)** y apoyo de Inteligencia Artificial.

## Problema
Los estudiantes olvidan sus tareas y fechas de entrega.

## Funcionalidades
- Agregar tarea (con validación de título vacío)
- Marcar tarea como completada (con error si el id no existe)

Próximamente: listar tareas y eliminar tarea.

## Tecnologías
Python 3, pytest, Git/GitHub, GitHub Actions, VS Code, ChatGPT.

## Cómo ejecutar
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
pytest
```

## Prácticas XP aplicadas
1. **Programación en parejas:** roles Driver/Navigator alternados.
2. **TDD:** ciclo Red, Green, Refactor (ver historial de commits).
3. **Refactorización** con recomendaciones de IA.
4. **Integración continua** con GitHub Actions.

## Integrantes
- Agenis Tejada
- Gerbi Brito

## Evidencias de IA
Capturas en `docs/evidencias-ia/`.