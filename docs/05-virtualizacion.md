# 05 Virtualización e instalación de Windows Server

## Configuración instalada y observada

| Parámetro | Valor vigente |
|---|---|
| Host | Windows Pro, Hyper-V; misma PC física que PC-ADM de prueba |
| Recursos del host | 15,25 GB RAM visibles, 12 procesadores lógicos |
| VM | SRV-01, generación 2, Secure Boot enabled |
| CPU/RAM | 2 vCPU / 4096 MB; se indicó RAM fija |
| Disco | 60 GB; padre Dynamic36MiB y AVHDX activo15,63GiB observados |
| Ubicación | En D:; última captura muestra base D:\TFI-Redes\SRV-01\SRV-01; verificar ruta exacta del disco antes de mantenimiento |
| Invitado | Windows Server 2025 Standard Evaluation (Desktop Experience), inglés |
| Red | Una NIC a vSwitch-ADM, External sobre ASIX USB to Gigabit Ethernet Family Adapter |
| Host sharing | Allow management operating system to share this network adapter activado |
| VLAN | Debe estar desmarcada en switch y VM; ID2 marcado fue corregido por indicación |

vSwitch-ADM conecta directamente a la LAN física de Administración; no usar Default Switch (NAT) ni WSL. El anfitrión conservó .60/26 gateway .1 en **vEthernet (vSwitch-ADM)**; no duplicar IPv4 en la NIC física. HOST-01 .11 es una reserva futura del diseño, no IP actual; no hay host físico adicional ni cable extra por crear esta VM.

## Procedimiento de referencia, ya realizado

1. New → Virtual Machine: nombre SRV-01, almacenamiento en D:, Generation 2, 4096 MB y dos procesadores desde Settings → Processor.
2. Conectar una NIC a vSwitch-ADM con VLAN desmarcada. Crear disco virtual de 60 GB y montar ISO oficial inglesa. No recrear VM/disco que ya contiene el dominio.
3. Arrancar y presionar tecla en Press any key to boot from CD or DVD. Si se pasa el aviso, reiniciar y reintentar; no se requirió desactivar Secure Boot.
4. Elegir Standard Evaluation (Desktop Experience), aceptar licencia y seleccionar solo el disco virtual de la VM. Setup crea particiones. No tocar discos físicos del host.
5. Establecer contraseña privada de Administrator. Tras promoción, el acceso es TECNO\Administrator con la contraseña administrativa, no DSRM.
6. Renombrar invitado SRV-01 y reiniciar. IPv4 .10/26, gateway .1, DNS preferido .10 y alternativo vacío; una sola NIC, IPv6/firewall conservados.
7. Set-TimeZone -Id "Argentina Standard Time" aplicado; comprobar hora real y sincronización, no solo zona.

Se comenzó con ISO española, se descartó esa VM antes de instalar y se recreó en inglés. Hyper-V puede conservar discos al eliminar una VM: verificar VHDX anteriores y respaldo antes de cualquier limpieza. No eliminar archivos solo por semejanza de nombre.

## Memoria y espacio

Falló arranque con 6144 MB (0x800705AA) y con 4096 MB (0x8007000E). Había 2,99 GB libres en host; liberar aplicaciones hasta 7,01 GB permitió arrancar a 4 GB. Mantener margen para host y VM. D: tenía 89 GB libres al inicio, cifra que ya cambió con ISO/discos. No acumular checkpoints ni confundir disco virtual de 60 GB con consumo fijo garantizado. Respaldo y tipo de checkpoints final por verificar; no considerar un checkpoint como respaldo del DC.

## Verificaciones realizadas y mantenimiento pendiente

Server .10/26 → AP-ADM .2: 4/4. SOP .120 → .10: 4/4 informado tras regla ICMP limitada. DNS A y SRV probados desde ADM/SOP; ver [evidencia](../evidencias/2026-11-29-server-ad-dhcp.md). No hay captura específica SOP→Server que vuelva a demostrar ausencia de NAT; las capturas anteriores prueban flujos entre PC.

Regla aplicada en SRV-01, no repetir si existe:

```powershell
New-NetFirewallRule -Name "TFI-Ping-Clientes" -DisplayName "TFI Ping desde clientes de prueba" -Direction Inbound -Action Allow -Protocol ICMPv4 -IcmpType 8 -LocalAddress 192.168.50.10 -RemoteAddress 192.168.50.60,192.168.50.120 -Profile Any
```

Pendientes: respaldo compatible de Server/DC, comprobar ubicación/tipo de VHDX y espacio, retirar ISO del arranque cuando corresponda, revisar checkpoints, actualizaciones/evaluación y sincronización horaria. No hay Internet de laboratorio. No agregar segunda NIC al controlador ni convertirlo en router. G1 mantiene cierre formal pendiente por tabla/gateway WAN; lo observado del Server no elimina esa limitación.

## Estado posterior30/11

Host pasó a DHCP .20 y SOP a .80; Server permanece fijo .10. Padre real D:\TFI-Redes\SRV-01\SRV-01\Virtual Hard Disks\SRV-01.vhdx y AVHDX hijo en misma carpeta; cadena preservada. Exportación Hyper-V completada con carpetas esperadas en D:\TFI-Respaldos\Exportacion-20261130\SRV-01. No restauración ensayada; ver [respaldos](respaldos-recuperacion.md). Las menciones .60/.120 anteriores son históricas. Revisar las reglas ICMP antes de usarlas con leases nuevos. No volver a crear/importar la VM para retomar una reunión.
