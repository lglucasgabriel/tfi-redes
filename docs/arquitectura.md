# Arquitectura de referencia03/12/2026

Prevalece [guía integral](guia-completa-desde-cero.md) e [imagen final](diagramas/topologia-final.png). SW-ADM TL-SF1008D: routerWAN,host/VM,AP ydosclientes LAN. SW-SOP TL-SF1005DV14.0: routerLAN,AP porLAN yclienteUSB; otrocliente y móvil porWi-Fi. Total8cables, sin enlace directo entre switches. Host y VM comparten cable, no confundirlos con cliente ADM distinto.

IPs fijas .1/.65router,.2/.66AP,.10server. Host/clientesDHCP; .11solo reserva histórica. Relay en R-01,noAP. [Límites actuales](estado.md).

## Historial arquitectónico

# Arquitectura en implementación experimental — R-01

Actualizado: 30/11/2026. Dos LAN, un router físico y dos AP. **Clientes y móviles funcionaron en pruebas integradas, con recuperación de incidente DHCP; G1 conserva tabla efectiva/gateway pendiente**. La migración fue autorizada como prueba controlada; el diseño anterior se conserva en Git y en [el registro histórico](historial-router-dos-lan-transito.md). No se declara infraestructura final validada.

## Topología y roles

```text
PC-ADM/host (DHCP .20) ─┐
VM SRV-01 (.10) ──┴─ vSwitch-ADM/ASIX ── SW-ADM ── WAN R-01 (.1/26)
                                         │                │ routing
                                         └─ AP-ADM (.2)   LAN R-01 (.65/26)
                                              │                │
                                           Wi-Fi ADM      LAN AP-SOP (.66)
                                                               │
                                                          Wi-Fi PC-SOP (DHCP .80)
LAN WR850N también → switch SOP → PC SOP cableadas (modelo/puertos por relevar)
```

R-01 es el TL-WR850N. Su WAN sirve a Administración, no a un proveedor. Su switch LAN integrado sirve a Soporte. TL-SF1008D es SW-ADM; el operador añadió un switch no administrable SW-SOP con funcionamiento informado y modelo/puertos por relevar. El MW325R funciona como AP mediante puente LAN/Wi-Fi y DHCP apagado; su WAN queda vacía. Zyxel, Belkin y MT882 quedan fuera del montaje activo. No hay Internet, VLAN, pfSense ni tránsito /30 en esta prueba.

## Direccionamiento

| Elemento | IP/prefijo | Gateway / estado |
|---|---|---|
| Administración | 192.168.50.0/26 | Máscara 255.255.255.192; hosts .1–.62; broadcast .63 |
| Soporte | 192.168.50.64/26 | Máscara 255.255.255.192; hosts .65–.126; broadcast .127 |
| R-01 WAN | 192.168.50.1/26 | Gateway WAN .10 provisional; ver advertencia inferior |
| R-01 LAN | 192.168.50.65/26 | Gateway de Soporte |
| AP-ADM WA830RE | 192.168.50.2/26 | Gestión; gateway .1 configurado durante preparación |
| AP-SOP MW325R | 192.168.50.66/26 | LAN Manual; no hace routing para clientes |
| PC-ADM/host | 192.168.50.20/26 (DHCP observado) | .1; DNS/DHCP .10; vEthernet (vSwitch-ADM); no reserva confirmada |
| PC-SOP temporal | 192.168.50.80/26 (DHCP observado) | .65; DNS/DHCP .10; Wi-Fi TFI-Soporte; no reserva confirmada |
| SRV-01, instalado | 192.168.50.10/26 | .1; DNS propio .10; AD/DNS operativos |
| HOST-01, reserva | 192.168.50.11/26 | No aplicado: host actual comparte PC-ADM DHCP .20; no duplicar .11 |
| DHCP ADM, ámbito Active | .20–.49/26 | Gateway .1, DNS .10 |
| DHCP SOP, ámbito Active | .80–.109/26 | Gateway .65, DNS .10 |

Cada /26 ofrece 62 hosts; las redes no se solapan. .60/.120 fueron IP manuales de diagnóstico y ya no están asignadas; .20/.80 son concesiones observadas dentro de los pools. .129/.130 pertenecen al diseño histórico y no se usan en el montaje actual. Las dos redes deben aparecer directamente conectadas: no necesitan rutas estáticas entre sí.

## Limitación abierta: gateway WAN

El formulario rechazó 0.0.0.0 con error 80301. Se observó una WAN guardada con gateway **192.168.50.10** y DNS .10, interfaz ipoe_eth_0_0_s. Esto supera la validación del formulario, pero **SRV-01 no es un router ni un siguiente salto válido para salida externa**. No normalizar esta concesión como configuración final. Falta revisar la tabla efectiva y resolver la ruta por defecto. No afirmar que el selector de interfaz prueba ausencia de default route. No hay evidencia de un bucle observado; sí un riesgo de ruta incorrecta fuera de las redes conectadas.

## Servicios existentes

Dominio tecno.test y NetBIOS TECNO ya creados, DNS A/SRV probado desde ambas LAN. Creada OU TFI2026 con Usuarios/Grupos/Equipos; SRV-01 permanece en Domain Controllers. Cuentas adm01, adm02, sop01, sop02, sop03; grupos GG_Administracion y GG_Soporte. SMB Administracion, Soporte y Comun con permisos diferenciados; intranet.tecno.test → .10 mediante IIS. Una NIC del Server en Administración y conmutador externo de Hyper-V, sin NAT del hipervisor.

DHCP central en .10 instalado/autorizado Running, ambos ámbitos Active y concesiones .20/.80 verificadas. Relay **en R-01 LAN .65**, no en Mercusys. Relay configurado destino .10, giaddr .65 y DORA capturado; tras reinicio WR850N renovación SOP válida según operador. Ambos AP y el servidor DHCP local de R-01 deben permanecer apagados como servidores DHCP; el modo relay no equivale a servidor local. G1 formal conserva las limitaciones indicadas; servicios integrados fueron probados después según C01–C20.

## Historial de condiciones verificadas de forwarding

Las PC .60 Ethernet ADM y .120 Wi-Fi SOP intercambiaron ping 4/4 en ambos sentidos. Capturas en ambos receptores conservan origen; tras reiniciar R-01 se repitieron pings exitosos según operador. R-01 tiene SPI IPv4 **desactivado** como concesión autorizada del laboratorio: con SPI activo ADM→SOP no llegaba al receptor aun con ruta corregida. Firewalls Windows permanecen activos con reglas ICMP de host limitadas. Ver [evidencia](../evidencias/2026-11-29-routing-verificado.md). Alta, IP y reglas para otros clientes en [incorporación](incorporar-dispositivos.md). Posteriormente DNS A/SRV fue validado desde ambas LAN; DHCP Relay se verificó después; acceso SMB de alumno, GPO cliente e IIS SOP/móviles siguen pendientes. Ver [sesión Server](../sesiones/2026-11-29-server-ad-dhcp.md).

## Corte histórico de preparación30/11

Shares reales C:\Datos\Administracion/Soporte/Comun, NTFS/SMB según grupos. GPO TFI-Equipos300s y TFI-Usuarios unidadesA/S/Z; no prueba en clientes definitivos aún. IIS TFI-Intranet C:\TFI\Intranet, nombre intranet.tecno.test/.10 probado en Server/ADM, PTR canónico SRV-01. Copias privadas GPO y exportación Hyper-V, sin restauración ensayada. [Guía para el equipo](retomar-con-equipo.md).

## Actualización posterior a la reunión

Las descripciones «clientes/móviles pendientes» de las secciones anteriores representan el corte de preparación. [C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md) registra login real en ambas LAN, permisos, mapeos, intranet SOP y móviles informados. SW-SOP operativo según pruebas; modelo/puertos siguen pendientes. Las IP .81/.84/.26 son leases observadas, no reservas ni asignaciones fijas por persona. Host continúa compartido con SRV-01.

Reinicio de ASIX físico en host recuperó ARP externo de VM; reintroducción SW-ADM mantuvo HTTP. DHCP central sigue .10 y relay .65; incidentes Declined se registran sin rediseñar ni ampliar pools. Las limitaciones gateway WAN y cierre formal G1 permanecen. El diagrama actualizado representa montaje lógico, no reemplaza fotos de puertos.
