# Diagnóstico y recuperación

Para la demostración, seguir [Rutina antifallo inicial](rutina-antifallo-inicial.md). El segundo episodio ASIX/SMB y recuperación de S:/Z: están en [R01–R10](../evidencias/2026-11-30-recuperacion-smb.md); no hubo cambios de ACL ni bloqueo IP aplicado.

## Secuencia

1. Alimentación/fuente y cable correcto.
2. Link Ethernet, puerto y tipo de cable.
3. IP, máscara, gateway y ausencia de direcciones duplicadas.
4. Rutas de ida y vuelta y ausencia de NAT entre las LAN.
5. Firewall y servicio concreto.
6. DNS, reloj, identidad y permisos.

Cambiar una cosa por vez y registrar el efecto. Una dirección distinta en cada sector no prueba aislamiento si hay un cable LAN-LAN accidental.

| Síntoma | Revisar |
|---|---|
| WAN de R-01 sin enlace | Cable switch ADM–WAN R-01 y LEDs; no conectar switch a LAN SOP |
| Gateways locales se alcanzan pero hosts no | Forwarding, rutas de retorno, gateways y firewall de host |
| Captura muestra IP del router en lugar del cliente | NAT aún activo; G1 no aprobado |
| WAN rechaza gateway cero (80301) | Restricción observada; gateway .10 provisional no es solución final; revisar tabla efectiva |
| .169.254.x.x en cliente | Enlace y DHCP/relay; es autoconfiguración, no una concesión correcta |
| Cliente recibe IP del router | DHCP ajeno activo o cliente unido a otra red |
| Soporte sin DHCP aunque ámbito existe | Relay LAN .65, destino .10, giaddr y UDP de ida/retorno |
| Responde por IP, falla nombre | DNS del cliente .10 y registros internos |
| No une al dominio | Edición Windows, DNS SRV, reloj, puertos y G1 sin NAT |
| Permiso inesperado | Cuenta/sesión SMB reutilizada, grupos y ACL heredadas |
| Móvil asociado pero sin servidor | DHCP, bridge del AP, invitados/aislamiento, rutas y firewall |
| VM invisible físicamente | NIC en conmutador externo Ethernet, sin NAT/etiqueta VLAN |

## Recuperación

Conservar privadamente respaldo de router/AP, credenciales administrativas y documentación de IP actual. Si se pierde acceso tras cambiar gestión, conectar PC aislada con IP temporal de la nueva subred; no resetear como primer recurso.

Respaldar archivos del laboratorio fuera de la VM. Para AD, planificar respaldo compatible de estado del sistema; copiar carpetas no restaura el dominio. Un checkpoint no sustituye respaldo ni se acumula sin revisar espacio.

Si un firmware impide routing sin NAT o relay, registrar bloqueo técnico y detener la etapa dependiente. El informe debe explicar la limitación y la decisión necesaria; no presentar un montaje parcial como cumplimiento completo.

## Incidentes resueltos el 29/11/2026

- Find-NetRoute en ADM elegía Wi-Fi doméstico aunque el destino fuera Soporte; desconectarlo dejó Ethernet .60 vía .1. ping -S por sí solo no sustituye comprobar ruta.
- SOP perdió asociación Wi-Fi y no tenía IPv4: ping -S .120 daba Error general. Reiniciar PC y reconectar TFI-Soporte recuperó el control local.
- Con rutas correctas, ADM→SOP no llegaba con SPI IPv4 activo. Desactivarlo de forma autorizada en R-01 permitió ping bidireccional; Windows Firewall quedó activo. No extrapolar a otros dispositivos ni desactivar seguridad sin diagnóstico.
- Tras reiniciar R-01, SOP había quedado en Wi-Fi doméstico: ADM recibía Destination host unreachable desde .1. Corregir SSID devolvió 4/4 en ambos sentidos. Los errores ICMP recibidos no son respuestas exitosas del destino.
- Pktmon captura el mismo paquete en varios componentes: comparar id/secuencia y sentido; no sumar duplicados. Una captura vacía o un filtro sin coincidencias exige control local y revisión de interfaz/filtros.

Comandos nativos y reglas para equipos nuevos: [incorporación](incorporar-dispositivos.md).

## Incidencias de Server y Hyper-V

- RAM host libre2,99 GB no permite arrancar VM4 GB; errores0x800705AA/0x8007000E. Liberar hasta7,01 GB permitió arranque a4096 MB; revisar memoria libre antes de aumentarla.
- UEFI sin SO tras pasar aviso DVD: reiniciar y presionar tecla a tiempo. No se requirió deshabilitar Secure Boot.
- Ethernet invitado Not connected: revisar Settings → Network Adapter → vSwitch-ADM. VLAN2 marcada accidentalmente debe desmarcarse en esta red sin VLAN.
- Tras external switch, host .60 se conserva en vEthernet (vSwitch-ADM), no en NIC física. Renovar/cambiar IP del host ahí, no en Server.
- Aviso DNS delegation sin zona padre fue el único aviso visible y no bloqueó promoción del bosque aislado. Todos los controles previos pasaron; no generalizar a cualquier error DNS.
- Waiting for DHCPServer durante Restart-Service terminó en Running; verificar estado final antes de tratarlo como fallo.
- Get-DhcpServerv4Scope Inactive indica ámbitos sin entrega; DNS funcional no prueba DHCP. Cliente sin lease exige revisar activación y autorización antes de tocar relay.
- Cuando ADM deje .60, reglas ICMP limitadas a esa dirección pueden bloquear ping aunque DHCP/DNS funcionen. Actualizar filtros y registrar IP real, sin apagar firewall.

Detalle: [sesión Server](../sesiones/2026-11-29-server-ad-dhcp.md).

## Incidentes de servicios30/11

- DHCP Enable del WR850N despliega Relay/Remote Server Address: seleccionar Relay, no servidor local.
- SOP recibe una IP entre .80–.109, no necesita ver el límite109 en ipconfig. Confirmar gateway/DHCP Server/DNS y lease real.
- Campo giaddr .65 identifica SOP aunque relay salga por .1. Captura DORA completa, no confundir duplicados Pktmon con retransmisiones.
- Select Groups no busca adm01; abrir usuario Member Of y agregar grupo correcto. Initials no es logon name.
- Convertir herencia a explícita en shares y no volver a Enable inheritance; Users amplios se retiraron, admins/SYSTEM se conservaron.
- Mapeo está en User Configuration → Preferences → Drive Maps, no en Computer Configuration. Security Group targeting usa User in group.
- Backup-GPO tiene DisplayName, no GpoDisplayName: columna vacía por Select-Object erróneo no equivale a fallo de backup.
- AVHDX15,63GiB no es toda la VM: consultar ParentPath; padre Dynamic36MiB. Export-VM incluye configuración/discos/checkpoints, copia presente no implica restauración validada.

No compartir claves/exports en el repo público. [Respaldos](respaldos-recuperacion.md) y [reunión](retomar-con-equipo.md).

## Incidentes de clientes definitivos y enlace físico

- Host ARP gateway Reachable y VM Unreachable no se resuelve solo con confirmar TCP80 host→VM: ese tráfico puede quedarse en el switch virtual. Revisar vínculo External ASIX y Untagged, comparar ARP en host/invitado y recorrido físico. Tras reiniciar ASIX del host reapareció ARP válido en VM; SW-ADM volvió sin perder intranet. Reiniciar Ethernet dentro de guest no reinicia ASIX.
- Cambiar cable ASIX de ADM a LAN SOP mueve también salida de VM y deja .10/26 en lado incorrecto. Evitarlo para gestión del router. El ping sin respuesta puede coexistir con ARP Reachable; error «Destination host unreachable» recibido no es éxito de destino.
- .81 Duplicado/APIPA impedía login y DNS. Eventos4199 identificaron hardware conflictivo; no se publica su MAC. Se agotó DHCP por24 BAD_ADDRESS y6 Active; limpieza acotada con copia previa y seguimiento. [DHCP](07-dhcp-relay.md).
- Ningún resultado ms_bridge desde SRV-01 diagnostica la PC del cliente. Confirmar hostname/InterfaceDescription antes de intervenir. Ausencia del componente en consulta no implica instalarlo; VMware no es prueba de puente activo.
- «Dominio no disponible» exige asociación Wi-Fi correcta en login, IP sin duplicado, DNS .10 y SRV; entrar por cuenta local para diagnóstico si hace falta. No sacar del dominio por primer error.
- Carpeta UNC abre pero A:/S: no aparece: verificar identidad/grupos, General de Drive Map y resolver Group por selector/Check Names. Z: por sí sola no valida targeting de sector.
- Get-WinEvent debe ejecutarse en PowerShell; CMD puede abrirlo escribiendo powershell. Error4098 ausente no demuestra ausencia de toda incidencia GPO.

Se propuso bloqueo IP temporal Inbound Block y posterior Remove-NetFirewallRule para practicar, pero no se ejecutó confirmado. No dejar reglas de ensayo activas por copiar una guía. [Relevo](../sesiones/2026-11-30-clientes-monitoreo-cierre.md).
