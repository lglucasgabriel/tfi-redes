# Accesos del equipo al laboratorio

El repositorio es público. Por elección explícita del operador al30/11/2026, los valores de contraseña se guardan en un **archivo privado fuera del checkout** y se comparten directamente con el equipo. No se adjunta ese archivo a issues, PR, capturas, HTML ni al historial Git. No publicar respaldos de VM o DSRM.

| Uso | Identidad | Cómo acceder |
|---|---|---|
| Administración cotidiana de estudiantes | TECNO\adm01, TECNO\adm02 | Contraseña temporal recibida privadamente; se indicó cambio obligatorio inicial |
| Soporte cotidiano de estudiantes | TECNO\sop01, TECNO\sop02, TECNO\sop03 | Misma modalidad; pertenencia GG_Soporte |
| Administración del servidor/dominio | TECNO\Administrator | Credencial administrativa privada, distinta función de DSRM; valor final no verificado en registro |
| Recuperación AD | Administrator en modo DSRM | Clave privada de recuperación; no usar para login normal del dominio |
| Router/AP/Wi-Fi | Panel o SSID correspondiente | Solicitar al operador; no se conocen valores confirmados de estas claves |

El operador informó una clave temporal común para las cinco cuentas del TFI; no afirmar que ya tienen contraseñas individuales ni que ya entraron. Política mínima12, complejidad, historial5, bloqueo5/15min; no probar claves repetidamente hasta bloquearlas. Completar cambio inicial en Windows antes de SMB móvil. No usar Administrator para validar permisos de estudiante.

Dominio: tecno.test / TECNO. Server: SRV-01 (.10). Sitio: http://intranet.tecno.test. Shares: \\SRV-01\Administracion, \\SRV-01\Soporte, \\SRV-01\Comun. Usuarios comunes no son Domain Admins. Guía de conexión y pruebas: [retomar con el equipo](retomar-con-equipo.md).
