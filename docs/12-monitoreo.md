# 12 Monitoreo, tráfico y seguridad

## Herramientas

Wireshark para paquetes, Monitor de rendimiento para carga/tráfico de interfaces, Visor de eventos para autenticación y servicios. No hace falta instalar una plataforma pesada para generar evidencia de tráfico, disponibilidad y eventos.

## Captura

1. Capturar en el cliente que genera la prueba o en la NIC de SRV-01 que recibe el tráfico. Identificar la interfaz correcta en la VM.
2. Generar una acción por vez: consulta DNS, DHCP inicial/renovación, ping, página HTTP o archivo SMB.
3. Anotar origen, destino, hora y protocolo. Un switch común no entrega todos los unicast ajenos al capturador; no declarar visibilidad total de la LAN.
4. En la prueba de routing conservar una captura que pruebe origen real .60/.120, sin traducción a las IP de R-01.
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

## Evidencia obtenida el30/11

Perfmon con Processor Information _Total % Processor Time, Memory Available MBytes escala0.01 y Network Adapter Bytes Total/sec escala0.0001, instancia Hyper-V; Network Interface no mostraba instancias y se sustituyó por Network Adapter. No conservar No Instances como medición. Una segunda CPU quedó desmarcada. Gráfico con tráfico visible no prueba saturación ni mide porcentaje de ancho de banda.

Pktmon512 bytes, todos los componentes, captura HTTP-SMB-20261130-141940; conversión pcapng6913 paquetes, logger No events lost y conversión Packet drop count569. No sumar duplicados de componentes ni interpretar alertas TCP como retransmisiones reales sin correlación. No desactivar seguridad SMB para analizar.

Wireshark4.6.10 x64 instalado en SRV-01 (Npcap1.89 también; USBPcap omitido). Filtros usados http, tcp.port == 445 y smb2.cmd == 8 || smb2.cmd == 9. GET/200 de raíz y404 de favicon; lectura de archivos SMB2 demostrada. Write a srvsvc es named pipe, no escritura de archivo. Truncamiento produce avisos Packet size limited y BoundErrorUnreassembled Packet: no inferir corrupción de originales.

Diez consultas HTTP de cliente sop02 con timeout5s e intervalo ~2s devolvieron200; media27.3ms,6–134ms. Es evidencia de disponibilidad de aplicación en ventana de18s, no0% pérdida ICMP ni uptime continuo. Tabla/CSV aportados y revisados; [transcripción](../evidencias/datos/2026-11-30-disponibilidad-http.csv).

Eventos Sistema de últimas2h incluyeron agotamiento DHCP (resuelto en capacidad), DNS externo sin Internet y KDC7/NTLM. Cinco servicios Running. No se implementó auditoría de objetos/SACL ni se inspeccionaron4624/4625 como parte de este cierre; no declararlo por haber revisado Sistema. [C13–C19 y capturas](../evidencias/2026-11-30-clientes-monitoreo-cierre.md).
