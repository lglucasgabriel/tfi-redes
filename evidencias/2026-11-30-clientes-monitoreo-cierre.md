# Clientes definitivos, móviles, monitoreo e incidentes — 30/11/2026

Actualización posterior a [F01–F20](2026-11-30-servicios-y-respaldo.md) y a la guía publicada al inicio de la reunión. Se registran salidas/capturas aportadas y confirmaciones expresas del operador. Las confirmaciones no se convierten en capturas adjuntas inexistentes. Equipos y usuarios se identifican de manera genérica; IP de cliente significa concesión observada, no reserva.

## Resultados y alcance

| ID | Prueba / fuente | Resultado y límite |
|---|---|---|
| C01 | DHCP de cliente SOP, ipconfig y captura | .81/26, gateway .65, DHCP/DNS .10, sufijo tecno.test, 8h. Intranet por nombre confirmada. Posteriormente hubo conflicto, ver C08 |
| C02 | Cliente ADM cableado, captura de renovación | .26/26, gateway .1 y sufijo tecno.test; regresó de APIPA a dirección del ámbito. La captura resumida no muestra por sí sola DHCP/DNS |
| C03 | Unión e ingreso a dominio, confirmaciones | Dos cuentas ADM adm01/adm02 y dos SOP sop01/sop02 utilizadas en clientes; objetos de PC movidos a TFI2026/Equipos según procedimiento y confirmaciones. No se publican nombres personales de PC |
| C04 | Cliente adm01: whoami y whoami /groups | tecno\adm01 y GG_Administracion habilitado; Z: inicialmente sola. Acceso UNC a Administracion permitido |
| C05 | Corrección A:/S: | En TFI-Usuarios se volvió a seleccionar cada grupo mediante Common → Targeting → Group (…) → Check Names; User in group. Tras actualizar/cerrar sesión, A:/Z: confirmadas; S:/Z: y pruebas SOP confirmadas después. No se inspeccionó XML para atribuir una causa interna concreta al filtro |
| C06 | Matriz de permisos con cuentas comunes | ADM modifica/guarda/borra archivos propios en Administracion y Comun, rechazo en Soporte; SOP modifica/guarda/borra en Soporte y Comun, rechazo en Administracion. Confirmaciones del operador, capturas conservadas por el equipo |
| C07 | GPO y bloqueo | Operador dio por realizadas las pruebas finales de unidades y bloqueo de 300s en clientes finalizados; HTML gpresult generado y guardado por el equipo. No se recibieron aquí los HTML para comprobar separadamente el listado de GPO de usuario/equipo |
| C08 | Conflicto IP repetido en cliente SOP | .81 marcada Duplicado, APIPA 169.254.x.x y fallo DNS/login. Evento Sistema4199 identificó MAC coincidente con un USB Ethernet de otra PC SOP. La otra interfaz mostraba .84 automática: no se probó IP manual ni mecanismo exacto del conflicto |
| C09 | Capacidad DHCP, salida de Server | LAN-SOP: 0 libres/30 ocupadas; 6 Active (.80–.85) y 24 BAD_ADDRESS/Declined (.86–.109). No eran 30 clientes activos |
| C10 | Limpieza y retorno controlado | Tras indicar exportación previa y retirada temporal del USB sospechoso, se eliminaron solo BadLeases de ámbito .64. Salida: Free24, InUse6, PercentageInUse20. El XML previo fue indicado; su contenido no fue inspeccionado |
| C11 | Reincorporación del cliente cableado | USB Ethernet SOP .84 Preferido/26, DHCP/DNS .10, gateway .65 y Wi-Fi desconectado comprobados. Operador confirmó luego todo bien; no se aportó salida final de BadLeases. Estabilidad breve informada, causa raíz no cerrada |
| C12 | Dos móviles | Operador confirmó Android/iPhone, intranet y carpetas funcionando tras guía: uno ADM y otro SOP, cuentas de sector, escritura/borrado propios y rechazo del otro sector. No unión AD de móviles. Faltan capturas originales de IP/lease/permisos incorporadas al repo |
| C13 | Cinco servicios, salida PowerShell | NTDS, DNS, Netlogon, DHCPServer y W3SVC Running durante pruebas posteriores al arranque |
| C14 | Perfmon, captura adjunta | CPU _Total, Memory Available MBytes escala0.01, Network Adapter Bytes Total/sec escala0.0001, instancia Hyper-V. CPU duplicada quedó desmarcada. Gráfico muestra actividad y variaciones, no medición de ancho de banda máximo ni saturación demostrada |
| C15 | Pktmon y conversión | HTTP-SMB-20261130-141940.etl capturado en SRV-01, todos los componentes, límite512 bytes. Stop: No events lost. Conversión: 6913 paquetes, 6913 formateados, Packet drop count569. Son contadores distintos; no atribuir 569 pérdidas de transferencia sin análisis |
| C16 | Wireshark4.6.10 x64 | Instalación en SRV-01; Npcap1.89 instalado con instrucciones de acceso restringido a administradores, sin captura802.11/compatibilidad WinPcap; USBPcap omitido por procedimiento. Apertura de pcapng y filtros observados |
| C17 | HTTP en Wireshark, captura adjunta | .81→.10 GET / y .10→.81 HTTP200. GET favicon.ico devuelve404: no es fallo de página principal. Request Host intranet.tecno.test visible; TCP80, origen SOP preservado en ese intercambio |
| C18 | SMB en Wireshark | TCP445 y SMB2 observados desde .81/.85/.26 a .10. Filtro smb2.cmd8/9 muestra Read Request/Response sobre archivos. Write seleccionado era srvsvc (named pipe), no prueba de escritura de archivo. No se afirma contenido completo ni dialecto exacto por etiqueta SMB2 |
| C19 | Disponibilidad HTTP, TXT/CSV revisados | 10 respuestas200 entre14:58:44 y14:59:02; 6–134ms, media27.3ms, mediana8.5ms. Una consulta cada ~2s, timeout5s. Es duración de petición HTTP, no RTT ICMP ni garantía de uptime continuo |
| C20 | Respaldo actualizado | Cuatro Backup-GPO con DisplayName y hora15:01:00–15:01:12; Export-DhcpServer con Leases sin error. Carpeta C:\TFI\Respaldos\Cierre-20261130-150055. Exportación completa posterior informada como guardada, no inspeccionada ni restaurada |

## Recuperación de enlace Hyper-V

El host veía ARP del gateway .1 como Reachable, mientras SRV-01 mostraba MAC nula/Incomplete/Unreachable. vSwitch-ADM era External sobre ASIX, NIC VM Ok y Untagged. El switch ADM se evitó temporalmente conectando ASIX directamente a WAN; la VM aún fallaba. Reiniciar inicialmente la NIC dentro del invitado no resolvió. Tras Restart-NetAdapter sobre Ethernet **del host ASIX**, SRV-01 obtuvo MAC del gateway Reachable y SOP→.10 TCP80 dio True. Volver a ASIX→SW-ADM→WAN mantuvo intranet funcional según operador. El ping a .1 siguió sin respuesta; ARP y TCP son evidencias distintas.

Esto documenta recuperación después de reiniciar el adaptador físico; no demuestra defecto permanente del controlador ni que un switch no administrable sea incompatible. Mover el ASIX al LAN SOP también mueve el enlace físico de la VM y deja sus IP ADM en el sector incorrecto. No repetirlo como acceso de administración normal.

## Incidente DHCP y eventos

La consulta de errores/advertencias de Sistema de las dos horas previas incluyó DHCP1063/1376/1020/1342: agotamiento del ámbito; DNS Client1014 para dominios públicos (compatible con red sin Internet); KDC7 y LsaSrv6038 (uso NTLM). Running de servicios no borra estas incidencias. Falta correlación adicional del KDC7 y evaluación del uso de NTLM; acceso SMB por IP puede usar NTLM, sin que esta captura atribuya cada evento a un cliente concreto.

La sospecha por MAC y el retorno estable solo con Ethernet no bastan para declarar causa raíz cerrada. No apareció ms_bridge en la consulta de la PC implicada; VMware presente no prueba puente ni DHCP externo. Un servidor ajeno con mismo nombre de intranet/DHCP fue informado y se indicó desconectarlo, pero no se documentó su IP ni se probó que originara esta serie de Declined. No se amplió el pool ni se apagaron firewalls. No borrar concesiones Active para ocultar el problema.

## Archivos revisados e incorporados

- [Perfmon del servidor](capturas/09-perfmon-servidor.png): captura aportada, sin datos personales visibles.
- [HTTP GET/200](capturas/10-http-get-200.png): captura aportada; contiene IP/MAC de infraestructura y cabeceras del navegador, sin credenciales visibles.
- [CSV de disponibilidad](datos/2026-11-30-disponibilidad-http.csv): transcripción fiel de las diez filas del CSV y TXT que se leyeron desde un medio extraíble. El medio ya no está disponible al incorporar; no es el archivo binario original ni una medición nueva.

La captura SMB muestra rutas con nombres personales; no se incorpora en bruto. Tampoco se publica pcapng, XML DHCP, HTML gpresult, discos ni respaldos. Los resultados se transcriben neutralmente. Las capturas de pruebas de clientes/móviles están informadas como guardadas por el equipo, no recibidas todas en este checkout.

## Límites antes de declarar entrega completa

- G1 conserva tabla efectiva/ruta por defecto provisional WAN .10 sin cierre formal; no se afirma aislamiento entre sectores.
- G2 y servicios integrados funcionaron en clientes/móviles; el incidente de conflictos tiene recuperación informada y seguimiento pendiente.
- Exportación final informada, sin listado final, hashes, capacidad posterior ni ensayo aislado de restauración; misma unidad D:.
- gpresult generado, no contenido completo revisado de equipo y usuario.
- No se recibió .pkt ni informe PDF final; reinicios adicionales y bloqueo IP solo se propusieron, sin ejecución confirmada.
