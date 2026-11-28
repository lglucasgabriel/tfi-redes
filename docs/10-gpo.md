# 10 Directivas de grupo

## Preparación

Clientes unidos a dominio, OU Equipos y Usuarios correctas, DNS y reloj estables. No aplicar GPO de cliente al controlador ni mover SRV-01 fuera de Domain Controllers.

## GPO de equipos

1. Abrir Administración de directivas de grupo.
2. Crear GPO TFI-Equipos vinculada a OU Equipos.
3. Configuración de equipo → Configuración de Windows → Configuración de seguridad → Directivas locales → Opciones de seguridad: establecer Inicio de sesión interactivo Límite de inactividad del equipo en 300 segundos.
4. Mantener firewall habilitado para el perfil de dominio. Usar reglas de servicio y origen limitadas al laboratorio; no abrir todos los puertos como política general.

## GPO de usuarios

1. Crear TFI-Usuarios vinculada a OU Usuarios.
2. En directivas de usuario de escritorio/panel de control, habilitar protector de pantalla protegido con contraseña y tiempo de espera coherente si se utiliza esa demostración. Registrar la ruta exacta según plantillas instaladas.
3. En Preferencias → Configuración de Windows → Asignaciones de unidades, crear unidad común hacia \\SRV-01\Comun.
4. Si se agregan unidades privadas, orientar cada preferencia al grupo correspondiente. El mapeo no sustituye ACL de SMB/NTFS.

## Contraseñas y bloqueo del dominio

La directiva de contraseñas de cuentas de dominio se configura a nivel de dominio, no solo en OU Usuarios. Revisar la política efectiva y modificar la GPO de cuentas del dominio de manera controlada.

Parámetros de laboratorio: longitud mínima 12, complejidad habilitada, historial 5, bloqueo después de 5 fallos, duración 15 minutos y reinicio de contador tras 15 minutos. Son decisiones del escenario, no una recomendación universal de producción.

No incluir contraseñas en capturas. Probar bloqueo solo con cuenta genérica de prueba y conservar una vía administrativa para desbloqueo; no bloquear la cuenta usada para configurar.

## Verificación

```powershell
gpupdate /force
gpresult /r
gpresult /h "$env:USERPROFILE\Desktop\GPO-TFI.html"
```

Comprobar GPO aplicadas y no solamente vínculos creados. Cerrar sesión/reiniciar si el ajuste lo requiere. Esperar bloqueo de pantalla, reautenticar y verificar las unidades y sus permisos. Registrar evidencia revisada; el informe HTML puede contener datos del entorno que deben revisarse antes de publicarlo.
