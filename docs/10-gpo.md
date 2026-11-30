# 10 Directivas de grupo

> **Actualización de cierre30/11:** ver [estado vigente](estado.md) y [C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Las secciones de preparación anteriores a la actualización final de esta guía son históricas; no repetir creación de servicios.

## Configuración existente

No crear duplicados. TFI-Equipos está vinculada a OU TFI2026/Equipos; TFI-Usuarios a Usuarios. Se crearon antes de tener clientes definitivos. No mover SRV-01 de Domain Controllers ni aplicar GPO de cliente al DC. Grupo/OU se refieren al objeto AD y usuario, no al sector del cable por sí solo.

### TFI-Equipos

Computer Configuration → Policies → Windows Settings → Security Settings → Local Policies → Security Options → Interactive logon: Machine inactivity limit = **300 segundos**, configurado según operador. Vínculo y GPO habilitados en captura. Firewall de clientes debe mantenerse activo; no se creó una política global para apagarlo. Bloqueo real a5min pendiente.

### TFI-Usuarios

User Configuration → Preferences → Windows Settings → Drive Maps, acción **Update**, Reconnect marcado, Connect as vacío, credencial del usuario:

| Letra | Ruta | Etiqueta | Item-level targeting |
|---|---|---|---|
| A: | \\SRV-01\Administracion | Administracion | TECNO\GG_Administracion, User in group |
| S: | \\SRV-01\Soporte | Soporte | TECNO\GG_Soporte, User in group |
| Z: | \\SRV-01\Comun | Comun | Sin filtro de sector; usuarios alcanzados por esta GPO |

No Computer in group ni Primary group. Lista A/S/Z y rutas observada; filtro A visible y S por procedimiento confirmado. No se configuraron credenciales embebidas. No se verificó retiro de mapeos tras cambios de membresía; si se requiere, preparar y probar expresamente. No se agregó política de protector de pantalla: bloqueo escogido a nivel equipo.

## Política efectiva de contraseñas/bloqueo

Se editó **Default Domain Policy** en el dominio, no en OU Usuarios. Get-ADDefaultDomainPasswordPolicy después de gpupdate /force devolvió:

| Campo | Valor |
|---|---|
| MinPasswordLength | 12 |
| PasswordHistoryCount | 5 |
| ComplexityEnabled | True |
| LockoutThreshold | 5 |
| LockoutDuration | 00:15:00 |
| LockoutObservationWindow | 00:15:00 |

Maximum password age42d y minimum1d se dejaron como aparecían; no se aportó consulta efectiva de esos dos campos. Allow Administrator account lockout apareció Enabled accidentalmente; se indicó desmarcar Define this policy setting para Not Defined, pero no se revalidó esa opción separada. No probar bloqueo sobre cuenta administrativa usada para configurar. Estos valores son del laboratorio, no recomendación universal de producción.

## Verificar en clientes al llegar

Unir dominio, mover PC a Equipos, usar cuenta en Usuarios y comprobar DNS/hora. Ejecutar en cliente:

```powershell
gpupdate /force
gpresult /r
gpresult /h "$env:USERPROFILE\Desktop\GPO-TFI.html"
```

Reiniciar/cerrar sesión si lo pide. Comprobar GPO aplicadas, bloqueo300s y unidades según grupo. gpupdate exitoso en Server solo confirma actualización del Server; no prueba aplicación en clientes. Revisar HTML antes de publicar.

## Respaldo realizado

Backup-GPO -All -Path C:\TFI\Respaldos\GPO devolvió cuatro registros y se copió la carpeta al host D:\TFI-Respaldos\GPO. Para futuras salidas usar **DisplayName**, no GpoDisplayName (propiedad errónea que dejó columna vacía). No repetir respaldo solo para cambiar presentación. No se ensayó restauración; la copia GPO no incluye usuarios/DC ni sustituye exportación VM o respaldo de estado del sistema.

## Resultado con clientes y corrección de filtros

adm01 tenía Z: pero no A:; whoami/grupos confirmaron sesión/membresía y UNC de Administracion abría. No aparecieron eventos4098 en la consulta hecha. General A: era correcto. Se volvió a resolver GG_Administracion desde Common → Item-level targeting → Targeting → Group (…) → Check Names; luego gpupdate/cierre de sesión devolvió A:/Z:. Se repitió selección GG_Soporte para S:, y acceso de sector fue confirmado. No se leyó XML/SID interno para afirmar causa definitiva de targeting.

No confundir (…) de Location con selector Group: Location busca recursos de archivos y rechaza seleccionar un grupo. Bloqueo300s informado realizado, gpresult HTML generado por compañeros pero no recibido para inspección. Para futuras consultas en sesión de usuario: gpresult /h a carpeta Documentos; para datos de equipo puede requerirse consola elevada y consulta /scope computer. No asumir que un HTML generado sin abrirlo prueba ambas mitades.

Backup-GPO actualizado en C:\TFI\Respaldos\Cierre-20261130-150055\GPO: Default Domain Policy, TFI-Equipos, Default Domain Controllers Policy y TFI-Usuarios, salida con nombres/hora15:01 verificada. [Registro](../evidencias/2026-11-30-clientes-monitoreo-cierre.md).
