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
| NAT / Full-cone NAT | Desmarcados en perfil reabierto; origen preservado en capturas ICMP en ambos receptores |
| VLAN WAN / IPv6 WAN | Desmarcados |
| MTU / MAC | 1500 / Do NOT Clone MAC Address |
| IGMP Proxy | Desmarcado |
| RIPng | Desmarcado durante creación; no aparece en última captura IPv6 apagado |
| SPI | **IPv4 desactivado**, cambio autorizado que permitió ADM→SOP; concesión de laboratorio |
| DHCP local | Apagado |
| Relay | Activado hacia .10; giaddr .65/DORA capturados y persistencia tras ciclo WR850N confirmada |
| Static Routing | Tabla vacía observada; no hay ruta manual vía .130 |
| Wi-Fi R-01 | Apagado según registro anterior; reconfirmar persistencia |

## Migración e incidencias

Se guardó respaldo privado antes del cambio. LAN pasó de .1 a .65/26; PC pasó temporalmente de .60 a .120 para gestión. Windows exigió DNS al indicar gateway; se usó .10, sin afirmar que el servicio estuviera instalado.

Perfil WAN anterior reabierto: .129/30, gateway .130, DNS Cloudflare. **Contradice el registro previo que decía gateway cero**. Error 80301 al guardar .1/26 con gateway 0.0.0.0 tanto con DNS .10 como con 1.1.1.1/1.0.0.1. Cambiar solamente gateway .130 → cero manteniendo .129/30 reprodujo 80301. Eso aísla el rechazo del campo en ese formulario, no demuestra incapacidad total de routing.

Se eliminó el perfil WAN con autorización posterior. Crear nuevo perfil mostró Current Connection, ausente al editar, pero volvió a fallar gateway cero. Se confirmó lista WAN vacía antes del nuevo intento. Luego se observó el perfil .1/26 con gateway .10 y DNS .10. El guardado del formulario **no aprueba forwarding, NAT ni relay**. No se restauró ni reseteó el WR850N.

El default selector apunta a ipoe_eth_0_0_s, pero la tabla efectiva no se obtuvo. La red /30 y ruta .64/26 vía .130 dejan de corresponder. Ambas LAN están directamente conectadas; el forwarding ICMP ya se probó, pero falta inspeccionar la tabla efectiva y resolver gateway WAN provisional antes del cierre.

## Routing comprobado y pendientes de G1

La secuencia histórica de fallos y pruebas está en [relevo de routing](../sesiones/2026-11-29-routing-verificado.md). Dos hosts distintos .60 ADM Ethernet y .120 SOP Wi-Fi TFI-Soporte; ruta ADM por Ethernet vía .1, sin Wi-Fi doméstico. Con SPI activo ADM→SOP seguía fallando; desactivar solo SPI IPv4 permitió 4/4. Windows conserva sus firewalls con reglas ICMP limitadas.

Capturas en ambos receptores muestran origen .60 y .120 respectivamente, con solicitudes/respuestas completas; [evidencia E18–E31](../evidencias/2026-11-29-routing-verificado.md). Tras reiniciar solo R-01, el operador confirmó nuevamente 4/4 en ambos sentidos una vez corregido el SSID de SOP. La prueba inicial con SOP en Wi-Fi doméstico no cuenta como fallo de persistencia; Destination host unreachable desde .1 tampoco cuenta como éxito.

G1 tiene demostración funcional ICMP sin NAT y persistencia, pero **cierre formal pendiente** por inspección de tabla efectiva y tratamiento del gateway WAN .10. No afirmar validación de todos los protocolos. Generar respaldo privado actualizado; no confirmado aún. DHCP Relay fue verificado después, ver [evidencia30/11](../evidencias/2026-11-30-servicios-y-respaldo.md); clientes definitivos, móviles y servicios integrados siguen pendientes. Para nuevos clientes ver [incorporación](incorporar-dispositivos.md). No usar DMZ, port forwarding ni apagar globalmente Windows Firewall como sustitutos.
