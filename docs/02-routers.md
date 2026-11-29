# 02 R-01 TL-WR850N — implementación experimental

Fuente de hechos: capturas y resultados aportados durante 28–29/11/2026; ver [bitácora](../sesiones/2026-11-29-migracion-r01.md). No representa operación remota realizada por el agente documental. [Configuración anterior](historial-router-dos-lan-transito.md) solo histórica.

## Configuración actual observada / informada

| Parámetro | Valor |
|---|---|
| Modo | Router, confirmado en pantalla |
| LAN | 192.168.50.65/26; acceso al panel recuperado |
| WAN | Static IP 192.168.50.1/26; interfaz ipoe_eth_0_0_s |
| Gateway WAN | 192.168.50.10, provisional e incorrecto como salida final; ver arquitectura |
| DNS WAN | Primario .10; secundario 0.0.0.0 |
| NAT / Full-cone NAT | Desmarcados en perfil reabierto; sin captura de tráfico aún |
| VLAN WAN / IPv6 WAN | Desmarcados |
| MTU / MAC | 1500 / Do NOT Clone MAC Address |
| IGMP Proxy | Desmarcado |
| RIPng | Desmarcado durante creación; no aparece en última captura IPv6 apagado |
| SPI | Activo según configuración previa; no se informó apagarlo |
| DHCP local | Apagado |
| Relay | Selector y Remote Server Address observados; no activado/validado |
| Static Routing | Tabla vacía observada; no hay ruta manual vía .130 |
| Wi-Fi R-01 | Apagado según registro anterior; reconfirmar persistencia |

## Migración e incidencias

Se guardó respaldo privado antes del cambio. LAN pasó de .1 a .65/26; PC pasó temporalmente de .60 a .120 para gestión. Windows exigió DNS al indicar gateway; se usó .10, sin afirmar que el servicio estuviera instalado.

Perfil WAN anterior reabierto: .129/30, gateway .130, DNS Cloudflare. **Contradice el registro previo que decía gateway cero**. Error 80301 al guardar .1/26 con gateway 0.0.0.0 tanto con DNS .10 como con 1.1.1.1/1.0.0.1. Cambiar solamente gateway .130 → cero manteniendo .129/30 reprodujo 80301. Eso aísla el rechazo del campo en ese formulario, no demuestra incapacidad total de routing.

Se eliminó el perfil WAN con autorización posterior. Crear nuevo perfil mostró Current Connection, ausente al editar, pero volvió a fallar gateway cero. Se confirmó lista WAN vacía antes del nuevo intento. Luego se observó el perfil .1/26 con gateway .10 y DNS .10. El guardado del formulario **no aprueba forwarding, NAT ni relay**. No se restauró ni reseteó el WR850N.

El default selector apunta a ipoe_eth_0_0_s, pero la tabla efectiva no se obtuvo. La red /30 y ruta .64/26 vía .130 dejan de corresponder. Ambas LAN están directamente conectadas; falta probar el recorrido efectivo y resolver gateway WAN provisional antes del cierre.

## G1 y siguiente prueba

Resultados parciales constan en [evidencias](../evidencias/2026-11-29-resultados.md). ADM alcanza AP .2 y tiene ARP de WAN .1; ping a .1 no respondió. SOP informa ping a .65. Se informaron ADM .60 → SOP .120 y SOP .120 → AP .2 exitosos, sin salidas completas emparejadas. SOP → ADM .60 falló antes de crear regla ICMP limitada en Windows.

Primero obtener hostname/ipconfig de **dos PC distintas** y comprobar interfaces sin redes ajenas; publicar solo etiquetas genéricas. Repetir SOP .120 → ADM .60 con la regla ya creada, probar ambos sentidos, capturar IP origen real y destino en las NIC pertinentes y repetir tras reinicio de R-01. Mantener SPI y firewall activos. No desactivar SPI basándose solo en ping a la interfaz WAN; diferenciar acceso al router de forwarding. No DMZ ni reenvío masivo de puertos.

G1 pendiente hasta comunicación bidireccional entre hosts, sin NAT, con recorrido y persistencia documentados. Si hay bloqueo, registrar causa y decidir antes de cambios adicionales.
