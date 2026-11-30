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
