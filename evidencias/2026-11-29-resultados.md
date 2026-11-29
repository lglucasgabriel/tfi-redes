# Registro de evidencia — sesiones 28–29/11/2026

Fuentes: capturas y texto de terminal proporcionados en la sesión. No se publican conversaciones, credenciales, MAC de clientes ni nombres de equipo personales. No hay pcap/pcapng ni salidas de ambos hosts emparejadas. Los resúmenes no sustituyen capturas de integración faltantes.

| ID | Origen/destino o acción | Resultado / alcance |
|---|---|---|
| E01 | WR850N LAN Settings | .65/26, DHCP desmarcado, Second IP apagado; acceso a .65 recuperado |
| E02 | Selector DHCP Relay | Remote Server Address visible; nota exige NAT off; capacidad de menú, no G2 |
| E03 | Gateway cero WAN | 80301 con DNS .10 y públicos; falla cambiando solo gateway del perfil antiguo y creando nuevo |
| E04 | WAN guardada | .1/26, gateway y DNS .10; NAT/full-cone off en pantalla; no prueba de captura |
| E05 | Static Routing | Tabla vacía; no demuestra tabla efectiva ni ausencia de default route |
| E06 | WA830RE tras reboot | AP .2/26, SSID ADM, canal 1, 20 MHz en captura; DHCP/seguridad/WPS confirmados por operador |
| E07 | MW325R tras reboot | Persistencia informada; captura DHCP OFF; seguridad exacta aún pendiente |
| E08 | ADM .60 → .1 | 3 enviados, 0 recibidos; acceso ICMP WAN puede diferir de forwarding |
| E09 | ADM .60 → AP .2 | 4/4, 0% pérdida, <1 ms TTL64 |
| E10 | ARP Ethernet ADM | .1 y .2 con entradas dinámicas; no prueba routing |
| E11 | Pings iniciales ambiguos | .65 con TTL59 y 8–80 ms; .60 <1 ms TTL128 desde mismo prompt ADM. No contar como comunicación entre dos PC; posible autoping/recorrido por red ajena, sin causa probada |
| E12 | SOP Wi-Fi → .65 | Operador informa 4/4; ipconfig SOP emparejado pendiente |
| E13 | ADM .60 → SOP .120 | Operador informa éxito; salida detallada pendiente |
| E14 | SOP .120 → AP .2 | Operador informa éxito; salida detallada pendiente |
| E15 | SOP → PC-ADM .60 | Falló antes de crear regla ICMP específica |
| E16 | Regla ICMP ADM | Primer intento error 5 sin elevación; pegado con prompt produjo errores; ejecución limpia posterior devuelve Enabled True, PrimaryStatus OK, PersistentStore |
| E17 | SOP → .60 tras regla | **Pendiente**; sesión pausada antes de repetir |

G1: pendiente. G2: pendiente. Se requiere evidencia de hosts distintos, interfaces/rutas y ausencia de NAT, además de reinicio de R-01. Los éxitos parciales no justifican afirmar que el firewall Windows era la única causa ni que toda la infraestructura ya funciona.

## Continuación posterior

Este registro E01–E17 conserva el estado inicial; los pendientes de hosts, capturas ICMP y pings tras reinicio avanzaron después. Consultar [E18–E31: routing verificado](2026-11-29-routing-verificado.md) y [estado vigente](../docs/estado.md). SPI IPv4 pasó a off con autorización y las pruebas funcionales resultaron exitosas. Cierre formal G1 por tabla/gateway y G2 continúan pendientes.
