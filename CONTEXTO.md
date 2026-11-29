# Contexto operativo

TecnoSoporte implementa el TFI Redes 2026 para Administración y Soporte. Estado al 29/11: prueba de un router R-01 WR850N con WAN .1/26 en ADM y LAN .65/26 en SOP. WA830RE .2 AP-ADM al switch TL-SF1008D; Mercusys .66 AP-SOP por LAN-LAN al WR850N. Zyxel reserva tras acceso administrativo limitado. Sin Internet, VLAN, pfSense ni tránsito /30 actual.

La migración es experimental, no validación final. Gateway WAN .10 provisional por rechazo de cero; no es router válido. G1 pendiente de identidades, ping tras regla ICMP en PC-ADM, capturas sin NAT, tabla efectiva y persistencia R-01. G2 pendiente; DHCP local apagado, relay solo observado en menú. Server/AD/DNS/servicios previstos, no probados.

Leer docs/estado.md y sesiones/2026-11-29-migracion-r01.md antes de continuar. La publicación del progreso fue solicitada explícitamente aunque la prueba esté incompleta. Respetar neutralidad, secretos y separación de hechos observados, informados y pendientes. No hay recordatorio automático ni permisos para cambios adicionales por el solo hecho de leer estas guías.
