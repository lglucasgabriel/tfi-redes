# Arquitectura en implementación experimental — R-01

Actualizado: 29/11/2026. Dos LAN, un router físico y dos AP. **ICMP entre hosts sin NAT y persistencia tras reinicio comprobados; G1 pendiente de cierre formal por tabla efectiva/gateway, G2 pendiente**. La migración fue autorizada como prueba controlada; el diseño anterior se conserva en Git y en [el registro histórico](historial-router-dos-lan-transito.md). No se declara infraestructura final validada.

## Topología y roles

```text
PC-ADM/host (.60) ─┐
VM SRV-01 (.10) ──┴─ vSwitch-ADM/ASIX ── SW-ADM ── WAN R-01 (.1/26)
                                         │                │ routing
                                         └─ AP-ADM (.2)   LAN R-01 (.65/26)
                                              │                │
                                           Wi-Fi ADM      LAN AP-SOP (.66)
                                                               │
                                                          Wi-Fi PC-SOP (.120)
```

R-01 es el TL-WR850N. Su WAN sirve a Administración, no a un proveedor. Su switch LAN integrado sirve a Soporte. El único switch externo es el TL-SF1008D. El MW325R funciona como AP mediante puente LAN/Wi-Fi y DHCP apagado; su WAN queda vacía. Zyxel, Belkin y MT882 quedan fuera del montaje activo. No hay Internet, VLAN, pfSense ni tránsito /30 en esta prueba.

## Direccionamiento

| Elemento | IP/prefijo | Gateway / estado |
|---|---|---|
| Administración | 192.168.50.0/26 | Máscara 255.255.255.192; hosts .1–.62; broadcast .63 |
| Soporte | 192.168.50.64/26 | Máscara 255.255.255.192; hosts .65–.126; broadcast .127 |
| R-01 WAN | 192.168.50.1/26 | Gateway WAN .10 provisional; ver advertencia inferior |
| R-01 LAN | 192.168.50.65/26 | Gateway de Soporte |
| AP-ADM WA830RE | 192.168.50.2/26 | Gestión; gateway .1 configurado durante preparación |
| AP-SOP MW325R | 192.168.50.66/26 | LAN Manual; no hace routing para clientes |
| PC-ADM de prueba | 192.168.50.60/26 | .1; DNS .10 operativo; .60 en vEthernet (vSwitch-ADM) |
| PC-SOP de prueba | 192.168.50.120/26 | .65; DNS .10; Wi-Fi TFI-Soporte |
| SRV-01, instalado | 192.168.50.10/26 | .1; DNS propio .10; AD/DNS operativos |
| HOST-01, reserva | 192.168.50.11/26 | No aplicado: host actual comparte PC-ADM .60; no duplicar .11 |
| DHCP ADM, ámbito Inactive | .20–.49/26 | Gateway .1, DNS .10 |
| DHCP SOP, ámbito Inactive | .80–.109/26 | Gateway .65, DNS .10 |

Cada /26 ofrece 62 hosts; las redes no se solapan. .60 y .120 quedan fuera de los pools. .129/.130 pertenecen al diseño histórico y no se usan en el montaje actual. Las dos redes deben aparecer directamente conectadas: no necesitan rutas estáticas entre sí.

## Limitación abierta: gateway WAN

El formulario rechazó 0.0.0.0 con error 80301. Se observó una WAN guardada con gateway **192.168.50.10** y DNS .10, interfaz ipoe_eth_0_0_s. Esto supera la validación del formulario, pero **SRV-01 no es un router ni un siguiente salto válido para salida externa**. No normalizar esta concesión como configuración final. Falta revisar la tabla efectiva y resolver la ruta por defecto. No afirmar que el selector de interfaz prueba ausencia de default route. No hay evidencia de un bucle observado; sí un riesgo de ruta incorrecta fuera de las redes conectadas.

## Servicios instalados y pendientes

Dominio tecno.test y NetBIOS TECNO ya creados, DNS A/SRV probado desde ambas LAN. Pendiente OU TFI2026 con Usuarios/Grupos/Equipos; SRV-01 permanece en Domain Controllers. Cuentas adm01, adm02, sop01, sop02, sop03; grupos GG_Administracion y GG_Soporte. SMB Administracion, Soporte y Comun con permisos diferenciados; intranet.tecno.test → .10 mediante IIS. Una NIC del Server en Administración y conmutador externo de Hyper-V, sin NAT del hipervisor.

DHCP central en .10 instalado/autorizado Running, ambos ámbitos configurados Inactive; sin concesión verificada. Relay **en R-01 LAN .65**, no en Mercusys. Relay disponible en el panel, pero no configurado/validado en esta etapa. Ambos AP y el servidor DHCP local de R-01 deben permanecer apagados como servidores DHCP; el modo relay futuro no equivale a servidor local. No activar servicios dependientes como si G1 ya estuviera aprobado.

## Condiciones verificadas de forwarding

Las PC .60 Ethernet ADM y .120 Wi-Fi SOP intercambiaron ping 4/4 en ambos sentidos. Capturas en ambos receptores conservan origen; tras reiniciar R-01 se repitieron pings exitosos según operador. R-01 tiene SPI IPv4 **desactivado** como concesión autorizada del laboratorio: con SPI activo ADM→SOP no llegaba al receptor aun con ruta corregida. Firewalls Windows permanecen activos con reglas ICMP de host limitadas. Ver [evidencia](../evidencias/2026-11-29-routing-verificado.md). Alta, IP y reglas para otros clientes en [incorporación](incorporar-dispositivos.md). Posteriormente DNS A/SRV fue validado desde ambas LAN; DHCP Relay y demás servicios siguen pendientes. Ver [sesión Server](../sesiones/2026-11-29-server-ad-dhcp.md).
