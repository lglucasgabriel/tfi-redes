# Cómo trabajar en grupo

1. Clonar `https://github.com/lglucasgabriel/tfi-redes.git` y abrir esa carpeta en el agente/editor.
2. Leer AGENTS.md y el estado actual antes de ejecutar cambios.
3. Crear rama: `git switch -c codex/descripcion-tarea` o `<nombre>/<tarea>`.
4. Coordinar quién modifica cada dispositivo. No ejecutar configuraciones concurrentes sobre el mismo equipo.
5. Modificar la guía de su componente y registrar evidencia revisada, fecha y equipo.
6. Actualizar estado/tareas y agregar un relevo en `sesiones/`.
7. Revisar `git diff` y `git status`; no incluir secretos ni archivos personales.
8. Hacer commit, push de la rama y pull request a main. No usar push forzado sobre main.

Si no tienen permisos de escritura, el propietario debe agregar sus usuarios como colaboradores. No se conocen aún las cuentas del grupo. Cada agente requiere acceso desde la cuenta y máquina de su integrante; no copiar credenciales entre agentes.

Para iniciar una sesión nueva, copiar el prompt de `prompts/iniciar-agente.md`. Git sincroniza archivos, no pensamientos ni memoria en vivo. Revisar cambios remotos antes de empezar y no hacer pull sobre trabajo sin guardar sin revisar conflictos.
