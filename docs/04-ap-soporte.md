# 04 AP-SOP — Mercusys MW325R(EU) V2.0

El MW325R reemplaza al Zyxel **como AP de Soporte**, no al router central. Firmware observado: 2.2.1 Build 201115 Rel.70272n (4555). No se afirma selección de un modo AP dedicado: se implementa con puertos LAN/Wi-Fi y DHCP apagado.

## Acceso y preparación

En Zyxel VMG5940-T20K 2.00(ABMS.1)b1 se accedió por 192.168.1.1 al panel Telecom; había configuración Wi-Fi y PPP/servidores virtuales, pero no se obtuvo acceso LAN/DHCP/respaldo completo. /admin.html no funcionó. No se concluye que el hardware no pueda actuar como AP: limitación del acceso disponible. Queda desconectado y sin migrar.

El Mercusys conservaba .65 y DHCP sin respuesta: PC obtuvo APIPA 169.254.x.x. ARP de Ethernet permitió asociar .65 con la etiqueta; PC .120/26 accedió. Un panel genérico y descarga formLogin no bastaron para identificar modelo. En otro navegador apareció el panel MW325R. No se conocía contraseña; **el operador informó reset a fábrica**, perdiendo configuración previa. No hay respaldo anterior al reset confirmado. Después se accedió en .1.1 por DHCP y se creó clave administrativa privada. WAN Dynamic IP del asistente quedó sin cable: no se utilizará.

## Configuración aplicada

| Ajuste | Valor / evidencia |
|---|---|
| LAN IP Settings | Manual, 192.168.50.66/26; persistencia confirmada por operador |
| DHCP Server | OFF observado; OFF confirmado tras reinicio |
| Host Network / SSID | ON / TFI-Soporte |
| Seguridad | No Security desmarcado y contraseña privada informada; WPA2/AES aún por verificar explícitamente |
| Canal / ancho / modo | 11 / 20 MHz / 11bgn mixed, confirmados por operador |
| Potencia / SSID Broadcast | High / activado según procedimiento confirmado |
| AP Isolation | Desmarcado según procedimiento confirmado |
| Guest Network / WDS | OFF, confirmados por operador |
| WPS | No se observó control; no afirmar desactivación comprobada |
| WAN | Desconectada; sin función en el montaje |

La tabla DHCP mostraba concesión anterior .65 para PC, incompatible con gateway R-01 si se conserva. Confirmar PC .120 manual antes de integrar; una concesión residual no demuestra DHCP activo. IP fija .66 evita conflicto con R-01 .65.

Uplink **LAN Mercusys → LAN amarillo WR850N**. No usar WAN ni conectar al switch ADM. Se indicó respaldo posterior mediante System Tools; su archivo privado no fue inspeccionado. Persistencia tras reboot confirmada por operador; faltan evidencias de seguridad radio y captura de puente con tráfico integrado.

## Validación posterior integrada

PC-SOP .120 asociada a TFI-Soporte intercambió ICMP con PC-ADM .60; captura en SOP recibió origen .60 preservado y captura en ADM recibió origen .120. El puente LAN/Wi-Fi participa en el recorrido probado. Reinicio de R-01 seguido de reconexión al SSID correcto conservó alcance informado 4/4. Esto no sustituye la verificación WPA2/AES/WPS pendiente ni DHCP. Ver [evidencia](../evidencias/2026-11-29-routing-verificado.md).
