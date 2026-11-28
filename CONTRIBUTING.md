# Trabajo colaborativo

1. Clonar el repo y leer AGENTS.md y docs/estado.md.
2. Revisar git status y cambios remotos antes de editar. Crear rama `codex/<tarea>` o `docs/<tarea>`.
3. Trabajar por etapa y por equipo, coordinando para que no existan dos sesiones modificando el mismo dispositivo.
4. Mantener documentación neutral. No escribir nombres de integrantes ni asignar tareas a personas.
5. Registrar resultados con plantillas/resultado.md. No marcar aprobado lo que solo se escribió como procedimiento.
6. Actualizar estado y añadir relevo en sesiones/ con plantillas/relevo.md.
7. Ejecutar `python scripts/verificar_documentacion.py` y revisar diff. Revisar secretos también en binarios: el validador no reemplaza esa inspección.
8. Hacer commit, push de la rama y PR. No forzar main ni sobrescribir cambios ajenos.

La documentación no configura equipos automáticamente. Los agentes necesitan autorización para cada entorno; compartir el repo no comparte credenciales ni permisos de control remoto.
