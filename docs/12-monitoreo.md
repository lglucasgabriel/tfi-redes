# 12 Monitoreo, tráfico y seguridad

## Herramientas

Wireshark para paquetes, Monitor de rendimiento para carga/tráfico de interfaces, Visor de eventos para autenticación y servicios. No hace falta instalar una plataforma pesada para generar evidencia de tráfico, disponibilidad y eventos.

## Captura

1. Capturar en el cliente que genera la prueba o en la NIC de SRV-01 que recibe el tráfico. Identificar la interfaz correcta en la VM.
2. Generar una acción por vez: consulta DNS, DHCP inicial/renovación, ping, página HTTP o archivo SMB.
3. Anotar origen, destino, hora y protocolo. Un switch común no entrega todos los unicast ajenos al capturador; no declarar visibilidad total de la LAN.
4. En la prueba de routing conservar una captura que pruebe origen real .60/.120, sin traducción a las IP de tránsito.
5. En DHCP de Soporte comprobar relay y selección de ámbito, no solo existencia de una dirección configurada.

| Acción | Filtro orientativo |
|---|---|
| DHCP | `udp.port == 67 or udp.port == 68` |
| DNS | `dns` |
| ARP | `arp` |
| Ping | `icmp` |
| Intranet | `tcp.port == 80` |
| Archivos | `tcp.port == 445` |

Una captura de transporte cifrado no implica poder leer el contenido. SMB puede usar firma/cifrado; no deshabilitarlos para hacer más vistosa la evidencia.

## Disponibilidad y rendimiento

1. Tomar al menos diez muestras de conectividad con intervalo registrado y guardar respuestas, pérdida y latencia observada. Usar scripts/Medir-Disponibilidad.ps1 si está autorizado.
2. En Monitor de rendimiento agregar CPU, memoria disponible y bytes/segundo de la NIC de SRV-01. Anotar nombres de contadores reales, que dependen del idioma del sistema.
3. Generar una copia de archivo de prueba y observar el intervalo. Exportar una gráfica real con fecha y contexto; no crear valores simulados.
4. Revisar eventos Sistema y roles DNS/DHCP. Habilitar auditoría de inicio de sesión y revisar 4624/4625 en el contexto real.
5. Para acceso a archivos, configurar auditoría apropiada y SACL del recurso antes de esperar eventos de archivo; un inicio de sesión no prueba que se haya leído un archivo concreto.

## Riesgos y controles

| Riesgo | Control y límite |
|---|---|
| DHCP ajeno | Routers y AP sin servidor DHCP; comprobar origen .10 |
| Acceso a archivos indebido | Grupos y ACL; repetir prueba con identidades distintas |
| Credenciales expuestas | Claves privadas, capturas revisadas, nada de secretos en Git |
| Tráfico entre sectores no controlado | Routing sin NAT, reglas por redes/servicios, sin DMZ |
| Caída de un equipo | Backups privados y plan de recuperación; sin redundancia en el laboratorio |
| Concentración de roles | Reconocer que un único controlador es punto único de falla |
| HTTP sin cifrar | Solo contenido informativo; proponer HTTPS |

En la defensa, relacionar Ethernet/Wi-Fi y ARP con acceso a red, IPv4/ICMP con Internet, TCP/UDP con transporte y DNS/DHCP/SMB/HTTP con aplicación. ICMP no es TCP ni UDP. TCP confirma/ordena/retransmite; UDP no proporciona esas garantías de transporte. DNS puede utilizar ambos; DHCP utiliza UDP.
