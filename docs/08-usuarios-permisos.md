# 08 Usuarios, grupos y recursos

## Organización en AD

1. En Usuarios y equipos de Active Directory crear OU TFI2026 bajo tecno.test.
2. Crear dentro Usuarios, Grupos y Equipos. Mantener SRV-01 en Domain Controllers.
3. Crear grupos globales de seguridad GG_Administracion y GG_Soporte en Grupos.
4. Crear cuentas genéricas sin privilegios administrativos:

| Cuenta | UPN | Grupo |
|---|---|---|
| adm01 | adm01@tecno.test | GG_Administracion |
| adm02 | adm02@tecno.test | GG_Administracion |
| sop01 | sop01@tecno.test | GG_Soporte |
| sop02 | sop02@tecno.test | GG_Soporte |
| sop03 | sop03@tecno.test | GG_Soporte |

Usar contraseñas distintas y privadas. Si se exige cambio inicial, completarlo desde un cliente Windows antes de probar SMB móvil. No habilitar cuenta invitado ni agregar usuarios comunes a Domain Admins.

## Crear carpetas

Crear C:\TFI\Administracion, C:\TFI\Soporte y C:\TFI\Comun en SRV-01. Agregar archivos de prueba sin datos personales. Compartir cada carpeta con el mismo nombre; rutas de uso: `\\SRV-01\Administracion`, `\\SRV-01\Soporte`, `\\SRV-01\Comun`.

| Identidad | Administracion | Soporte | Comun |
|---|---|---|---|
| GG_Administracion | Modificar | Sin acceso | Modificar |
| GG_Soporte | Sin acceso | Modificar | Modificar |
| Administradores | Control total | Control total | Control total |
| SYSTEM | Control total NTFS | Control total NTFS | Control total NTFS |

## Permisos paso a paso

1. Propiedades de carpeta → Seguridad → Opciones avanzadas: inspeccionar la herencia. Deshabilitarla cuando sea necesario para retirar concesiones generales que contradigan la matriz.
2. Mantener SYSTEM y Administradores con control total. No eliminar esas entradas.
3. Otorgar Modificar al grupo autorizado, heredable a subcarpetas y archivos. En Comun otorgarlo a ambos grupos.
4. En Uso compartido avanzado → Permisos otorgar Cambiar al grupo autorizado y Control total a Administradores; retirar acceso amplio innecesario.
5. No agregar Denegar por defecto: basta ausencia de concesiones, siempre que no existan permisos heredados que abran acceso.
6. Revisar permisos efectivos: por red aplican SMB y NTFS juntos; prevalece la restricción efectiva de ambos niveles.

## Validación

Con adm01 crear, modificar y borrar un archivo de prueba en Administracion; comprobar rechazo en Soporte. Con sop01 realizar lo inverso. Ambas cuentas deben operar en Comun. Repetir desde una cuenta/móvil del otro sector cuando corresponda.

Cerrar sesiones y credenciales guardadas antes de cambiar de identidad; una sesión SMB previa puede reutilizar permisos. No validar la matriz con una cuenta administradora. Registrar usuario genérico, recurso, acción, resultado y evidencia sin contraseña.
