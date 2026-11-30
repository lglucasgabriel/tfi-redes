# 08 Usuarios, grupos y recursos

## Estado aplicado

OU TFI2026/Usuarios/Grupos/Equipos creadas, con protección accidental indicada y confirmada. SRV-01 permanece en Domain Controllers. Grupos creados por procedimiento Global/Security; membresías comprobadas por Get-ADGroupMember:

| Cuenta | UPN | Grupo |
|---|---|---|
| adm01 | adm01@tecno.test | GG_Administracion |
| adm02 | adm02@tecno.test | GG_Administracion |
| sop01 | sop01@tecno.test | GG_Soporte |
| sop02 | sop02@tecno.test | GG_Soporte |
| sop03 | sop03@tecno.test | GG_Soporte |

Se mantuvo Domain Users según procedimiento, sin privilegios administrativos. Operador informó una clave temporal común; se indicó User must change password at next logon en todas. No se incluyen claves en el repo público; [acceso del equipo](accesos-equipo.md). Si se exige cambio inicial, completarlo desde Windows antes de SMB móvil. Cliente definitivo, login y cambio real pendientes.

## Carpetas y permisos observados

Rutas reales **C:\Datos\Administracion**, **C:\Datos\Soporte**, **C:\Datos\Comun** (corrigen propuesta anterior C:\TFI). Shares del mismo nombre, comprobadas con New-SmbShare/Get-SmbShareAccess; rutas UNC \\SRV-01\Administracion, \\SRV-01\Soporte, \\SRV-01\Comun.

| Identidad | Administracion | Soporte | Comun |
|---|---|---|---|
| GG_Administracion | NTFS Modify / SMB Change | Sin concesión | NTFS Modify / SMB Change |
| GG_Soporte | Sin concesión | NTFS Modify / SMB Change | NTFS Modify / SMB Change |
| Administrators | Full NTFS/SMB | Full NTFS/SMB | Full NTFS/SMB |
| SYSTEM | Full NTFS | Full NTFS | Full NTFS |

Herencia desactivada en cada carpeta convirtiendo entradas; removidas dos Users y CREATOR OWNER, conservados Administrators/SYSTEM. Grupos con (OI)(CI)(M), admins/SYSTEM (OI)(CI)(F), sin (I) en la carpeta raíz. Sin Deny ni Everyone SMB. No reactivar Enable inheritance: reintroduciría permisos del padre. No cambiar ACL de C: completo ni de otros servicios.

Consulta de verificación ya usada:

```powershell
icacls C:\Datos\Administracion
icacls C:\Datos\Soporte
icacls C:\Datos\Comun
Get-SmbShareAccess -Name Administracion
Get-SmbShareAccess -Name Soporte
Get-SmbShareAccess -Name Comun
```

Shares creadas con -FullAccess BUILTIN\Administrators y -ChangeAccess grupo(s) de tabla; no volver a crearlas si existen. NTFS/SMB se combinan al acceder por red. El mapeo de unidades no sustituye estas ACL.

## Validación pendiente con cuentas comunes

adm01: crear/modificar/borrar en Administracion/Comun y rechazo en Soporte. sop01: inverso. Repetir desde ambos sectores y móviles requeridos. Cerrar sesiones/credenciales del recurso de prueba antes de cambiar identidad; no borrar indiscriminadamente conexiones del equipo. No usar Administrator para dar por aprobada la matriz. Registrar cuenta genérica, recurso, acción, resultado y captura sin clave. Consultar [guía de reunión](retomar-con-equipo.md).
