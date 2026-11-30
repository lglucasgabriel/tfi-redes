# Incorporar dispositivos — vigente30/11/2026

DHCP/relay ya funcionan con dos PC. AD/DNS/PTR, usuarios, shares y GPO están preparados; clientes definitivos/móviles todavía deben demostrar login, permisos, GPO y servicios. Usar [guía de reunión](retomar-con-equipo.md) y [accesos privados](accesos-equipo.md).

## Conectar y recibir configuración automática

| Sector | Cable o SSID | IPv4 automática /26 | Gateway | DNS/DHCP Server |
|---|---|---|---|---|
| Administración | Switch TL-SF1008D o TFI-Administracion | .20–.49 | 192.168.50.1 | 192.168.50.10 |
| Soporte | LAN libre WR850N/Mercusys o TFI-Soporte | .80–.109 | 192.168.50.65 | 192.168.50.10 |

Máscara255.255.255.192, sufijo tecno.test. Últimas concesiones ADM .20/SOP .80, no reservas ni direcciones a copiar manualmente. Clientes con IP/DNS automáticos en interfaz del laboratorio. Server .10, AP .2/.66 y router .1/.65 mantienen IP fija. .11 reserva no usada, .60/.120 antiguas manuales de diagnóstico.

Switch ADM a WAN WR850N; Mercusys LAN a LAN WR850N, WAN Mercusys vacía. No unir switch ADM a LAN amarillo WR850N. Switch adicional SOP posible con un único uplink LAN R-01, sin enlace a ADM; no incorporado/probado. DHCP local de AP/router apagado, solo Relay R-01 a .10. No ICS ni puentes Windows.

## Host compartido y redes ajenas

PC-ADM física aloja Hyper-V/Server. Su interfaz es **vEthernet (vSwitch-ADM)**, ahora DHCP .20; cambiar/renovar ahí, no en NIC física ni Server. VM una NIC externa ASIX, host sharing habilitado, VLAN desmarcada; no Default Switch ni WSL. En otros clientes usar Ethernet/Wi-Fi del sector. Server no se pone en automático ni se duplica .10 en host.

Arranque: red, host, SRV-01 y después clientes. Verificar RAM libre para VM4GB. Aviso sin Internet esperado. Durante pruebas desconectar red doméstica/VPN; SOP debe estar en TFI-Soporte. Comparar fecha/hora antes de unión al dominio.

## Diagnóstico nativo

```powershell
ipconfig /all
netsh wlan show interfaces
Find-NetRoute -RemoteIPAddress 192.168.50.10
Resolve-DnsName SRV-01.tecno.test -Type A -Server 192.168.50.10
Resolve-DnsName _ldap._tcp.dc._msdcs.tecno.test -Type SRV -Server 192.168.50.10
```

-Server .10 es diagnóstico, no prueba que Windows elija ese DNS normalmente. Verificar DNS recibido y resolución sin forzarlo. Renovar solo interfaz del laboratorio, nunca NIC fija del Server ni adaptadores ajenos. APIPA169.254 exige revisar enlace, ámbitoActive, autorización/relay; .1.x es red ajena. Ping sin respuesta no prueba IP libre. No usar .0/.63/.64/.127 para clientes.

## Firewall tras cambios de IP

Windows Firewall sigue activo. Reglas originales creadas antes de DHCP:

| Equipo | Regla | Filtros originales por revisar |
|---|---|---|
| ADM | TFI-Ping-Soporte | Local .60 / Remote .120 |
| SOP | TFI-Ping-Administracion | Local .120 / Remote .60 |
| Server | TFI-Ping-Clientes | Local .10 / Remote .60 y .120 |

ICMPv4 tipo8. No coinciden con nuevas concesiones .20/.80; ajustar filtros al interlocutor real o reserva documentada antes de repetir pings, sin duplicar reglas, abrir Any ni apagar firewall. No se confirmó ese ajuste aún. ICMP no habilita SMB/DNS/AD. Consultar Get-NetFirewallRule y Get-NetFirewallAddressFilter antes de modificar.

Usar IP actual para ping y -S, no copiar .60/.120 de sesiones históricas. Verificar ruta además de origen. Destination host unreachable desde gateway es fallo aunque resumen diga4 recibidos. Error general en SOP antes correspondió a Wi-Fi desconectado. R-01 NAT off/SPI IPv4 off es concesión de laboratorio aislado; no conectar WAN a Internet conservándola. Gateway WAN .10 sigue provisional, Server no es router; tabla efectiva pendiente.

## Incorporar usuarios y clientes

PC-SOP temporal no fue unida al dominio ni será necesariamente definitiva. Ping/DNS/DHCP no requieren unión ni instalar herramientas. Clientes definitivos necesitan Windows compatible, nombre único, DHCP/DNS/hora correctos y unión a tecno.test. Mover objeto PC a TFI2026/Equipos, no mover SRV-01 fuera de Domain Controllers.

Cuentas adm01/adm02 y sop01/02/03 ya creadas, contraseña temporal por archivo privado y cambio inicial indicado. Probar sector propio/Comun permitido y otro sector rechazado con cuentas comunes. GPO A:/Z: ADM, S:/Z: SOP y bloqueo300s configurados; aplicación real/gpresult pendientes. Cambio inicial desde Windows antes de SMB móvil. Autenticación SMB móvil no equivale a unión Windows al dominio.

Registrar equipo genérico, sector, interfaz/SSID/puerto, concesión/opciones, ruta, cuenta genérica y resultado. No claves/MAC/nombres personales en evidencias. No dar por probado acceso de las cinco cuentas por un solo éxito. [Matriz de permisos](08-usuarios-permisos.md).

## Capturas y recuperación

Pktmon nativo probó origen preservado entre PC y DORA/giaddr .65 en Server. ETL íntegros privados; [resúmenes revisados](../evidencias/2026-11-30-servicios-y-respaldo.md). Capturar brevemente en receptor correcto, revisar filtros y detener al terminar; duplicados por componentes no son intercambios distintos.

[Respaldos GPO/exportación](respaldos-recuperacion.md) presentes, restauración no ensayada. No recrear/importar bosque/VM/cuentas/shares/GPO para retomar. Apagar invitado normalmente, esperar Off, luego host y red; no borrar AVHDX ni arrancar copia del DC junto al original.
