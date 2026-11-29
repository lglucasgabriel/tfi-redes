# Diagnóstico y recuperación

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
