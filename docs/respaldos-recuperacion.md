# Copia compartida

**[Descargar servidor/documentación e importar aislado](servidor-compartido.md)**. Enlace aportado03/12/2026; restauración no comprobada aquí.

## Historial de respaldos

# Respaldos y recuperación al30/11/2026

## Qué existe

| Copia | Ubicación | Evidencia/límite |
|---|---|---|
| GPO invitado | C:\TFI\Respaldos\GPO | Cuatro objetos Backup-GPO sin error; nombres vacíos por propiedad de formato errónea |
| GPO fuera VM | D:\TFI-Respaldos\GPO en host | Copia de carpeta confirmada por operador; no restauración ensayada |
| Exportación VM | D:\TFI-Respaldos\Exportacion-20261130\SRV-01 | Export-VM sin error; carpetas Snapshots/Virtual Hard Disks/Virtual Machines verificadas |
| Router/AP | Respaldos privados previos informados | Actualización tras cambios SPI/relay por confirmar |

No subir exportación, discos, credenciales ni respaldos íntegros a Git. Copias en D: comparten unidad con VM original: no protegen contra pérdida física de D:. Se conserva exportación Hyper-V, no se afirma copia validada por importación ni System State de AD. Preservar toda su estructura; no copiar solo el disco que parezca más grande.

## Cadena de discos observada

Base D:\TFI-Redes\SRV-01\SRV-01\Virtual Hard Disks\SRV-01.vhdx, Dynamic, 37748736bytes, sin ParentPath. Disco activo diferencial AVHDX en misma carpeta, 16781410304bytes, ParentPath al VHDX. Cadena activa ~15,66GiB, nominal60GB; no es ocupación total medida de todos los posibles checkpoints. No se inspeccionaron nombres/tipos de todos los checkpoints ni se fusionaron.

Espacio D:61,3GB antes de exportación; espacio posterior pendiente. No borrar AVHDX ni editar ParentPath manualmente; depende del padre. Get-VHD consultó datos sin modificarlos. No atribuir un AVHDX por sí solo a corrupción: evidencia de disco diferencial.

## Cómo se obtuvo la copia

Shutdown normal del invitado, esperar Off indicado. En host elevado:

```powershell
Export-VM -Name "SRV-01" -Path "D:\TFI-Respaldos\Exportacion-20261130"
Get-ChildItem "D:\TFI-Respaldos\Exportacion-20261130\SRV-01"
```

No ejecutar otra vez contra esa ubicación sin planificar destino/capacidad. El listado solo prueba presencia de carpetas esperadas; faltan importación controlada y validación de integridad/arranque de una recuperación aislada. No arrancar copia de DC junto con original en el laboratorio. Una recuperación futura requiere decisión técnica, preservar original y revisar switch/IP/identidad antes de conectar.

## Retorno y apagado

Red→host→SRV-01→clientes. Después de exportación no se confirmó nuevo arranque de todos los servicios; verificar antes de pruebas. Para desconectar, shutdown Server, esperar Off, apagar host y luego retirar alimentación/cables etiquetados. No suspender host como si fuera apagado controlado de todos los servicios. Mantener copia adicional en otra unidad cuando esté disponible y validar restauración bajo aislamiento.

## Actualización de cierre, después de corregir GPO

En invitado se creó C:\TFI\Respaldos\Cierre-20261130-150055\GPO. Backup-GPO -All devolvió Default Domain Policy, TFI-Equipos, Default Domain Controllers Policy, TFI-Usuarios (15:01:00–15:01:12); Export-DhcpServer con Leases a DHCP.xml terminó sin error. Se indicó copiar carpeta completa al host D:\TFI-Respaldos; no se recibió listado que verifique separadamente esa copia.

Host consultó42.48GiB libres D: y cadena activa:

| Disco | Ocupado aproximado |
|---|---:|
| SRV-01_F297D07A-16FF-4EF0-8C07-F3E068B37D94.avhdx | 2.65GiB |
| SRV-01.vhdx (padre) | 16.16GiB |
| Total cadena activa | 18.81GiB |

Es una consulta posterior a la nocturna, no se deduce quién fusionó/cambió checkpoints. No es un inventario de todos los checkpoints ni tamaño garantizado de exportación. Se indicó apagar normalmente Windows, verificar VM Off y ejecutar en host:

```powershell
Export-VM -Name "SRV-01" -Path "D:\TFI-Respaldos\Exportacion-Cierre-20261130-1500"
```

Operador informó «ya se guardó». Se registra **exportación finalizada informada**, no verificación independiente: no salida de comando/listado/hashes/espacio final ni importación aislada. Preservar copia nocturna y nueva, conjunto completo de discos/configuración. Ninguna de estas copias en D: protege de pérdida de esa unidad.

Verificar sin modificar: carpeta completa del export, archivos de Virtual Machines/Virtual Hard Disks/Snapshots cuando corresponda, y GPO/DHCP fuera VM. No volver a exportar al mismo destino por una duda documental ni arrancar copia de DC junto con original. Para recuperar archivos en casa basta iniciar SRV-01 y entrar a C:\Datos dentro del invitado; red UNC del host puede necesitar adaptación, no borrar/recrear red del laboratorio sin plan.
