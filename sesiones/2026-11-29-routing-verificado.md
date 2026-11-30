# Relevo técnico — routing comprobado 29/11/2026

Continuación del [relevo de migración](2026-11-29-migracion-r01.md). Registrar este documento como estado posterior, sin borrar incidencias históricas. La publicación fue solicitada a main; la edición de archivos no opera dispositivos.

## Qué se hizo y qué resolvió cada paso

1. Se confirmaron dos equipos distintos: PC-ADM .60/26 por Ethernet y PC-SOP .120/26 por Wi-Fi. Las pruebas antiguas con ping a la propia PC no se reutilizaron como aceptación.
2. Se crearon reglas ICMPv4 entrantes limitadas en ambos Windows. El error Access denied inicial se resolvió usando PowerShell elevado y copiando solo el comando, sin prompt ni salida de error. Ambos firewalls Windows permanecieron activos.
3. SOP→ADM funcionó, ADM→SOP no. Se usó Pktmon nativo a pedido del operador. Capturas anteriores mostraban tráfico desde red doméstica .1.x, no el flujo requerido; no se atribuyó automáticamente a NAT.
4. La PC-SOP presentó desconexión Wi-Fi intermitente: ipconfig sin IPv4 y netsh wlan show interfaces desconectado, ping con origen .120 devolvía Error general. El reinicio y reconexión recuperaron alcance a .65. No se probó una avería permanente de hardware.
5. Find-NetRoute en ADM seleccionaba Wi-Fi doméstico .1.103/24 y gateway .1.1. Desconectarlo dejó Ethernet .60, next hop .50.1. Especificar ping -S no había sustituido la comprobación de ruta.
6. Aun con ruta correcta, ADM emitía echo request .60→.120 hacia la WAN del WR850N y SOP no los recibía. Se autorizó y aplicó desactivar **solo SPI IPv4 del WR850N**, sin DMZ, redirecciones ni apagar firewall de Windows. Después ADM→SOP obtuvo 4/4. SOP→ADM también 4/4. SPI off se registra como concesión del laboratorio, no recomendación universal.
7. Se capturó en cada receptor mientras el otro iniciaba ping. SOP recibió solicitudes con origen .60; ADM recibió solicitudes con origen .120; cuatro secuencias y respuestas en cada captura. Se confirmó ausencia de NAT para estos flujos.
8. Se reinició solo el WR850N, sin reset a fábrica. La primera repetición falló porque SOP había quedado en Wi-Fi doméstico: ADM recibía Destination host unreachable desde .1. Al volver SOP a TFI-Soporte, operador confirmó 4/4 desde cada PC. Los cuatro mensajes de error recibidos antes no eran cuatro respuestas del host destino.

## Configuración que queda

R-01 WAN .1/26, LAN .65/26, NAT/Full-cone off, SPI IPv4 off; gateway WAN .10 provisional. AP-ADM .2/26, AP-SOP .66/26, DHCP local de router/AP apagado. ADM al switch por cable y SOP por Wi-Fi TFI-Soporte. DNS .10 sigue previsto sin servicio confirmado. No se configuró DHCP Relay ni se instaló Server durante estas pruebas.

Las reglas de host y el procedimiento de alta están en [incorporación de dispositivos](../docs/incorporar-dispositivos.md). No extender automáticamente permisos a toda una subred ni abrir protocolos de Server por haber habilitado ping.

## Estado de aceptación y siguiente trabajo

Ver [evidencia E18–E31](../evidencias/2026-11-29-routing-verificado.md). La evidencia funcional ICMP sin NAT y persistencia está conseguida. Falta cerrar G1 formalmente revisando tabla efectiva y gateway WAN; G2 y servicios pendientes. Revisar la preparación de HOST-01/SRV-01, recursos/ISO/edición y NIC externa ADM; no presentar AD/DNS/DHCP como operativos. Mantener una sola NIC de datos en Server.

Generar respaldo privado actualizado del router tras SPI off; aún no confirmado. Pendiente comprobar cliente inalámbrico ADM y WPA2/AES/WPS disponible en Mercusys. No mezclar DHCP del laboratorio con redes domésticas. Ningún ETL íntegro, contraseña, PIN o exportación sensible se publica.

## Continuación posterior

[Server/AD/DNS/DHCP](2026-11-29-server-ad-dhcp.md) registra instalación posterior de SRV-01 en el host/PC-ADM, AD/DNS probado desde ambas LAN y ámbitos DHCP configurados Inactive. La preparación de Server pendiente en este relevo ya avanzó; usar [estado actual](../docs/estado.md) para retomar, sin borrar resultados históricos.
