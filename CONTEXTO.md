# Contexto operativo vigente — 30/11/2026

R-01 WR850N WAN .1/26 ADM y LAN .65/26 SOP, NAT off/SPI IPv4 off; TL-SF1008D ADM, WA830RE .2, MW325R .66 LAN-LAN a WR850N. Gateway WAN .10 provisional (no router), tabla efectiva pendiente. Switch SOP adicional no administrable conectado según operador, modelo/puertos/pruebas nuevas por registrar; conteo de cables actual por relevar. WR940N V6 consultado, se conserva WR850N.

Host es PC-ADM Windows Pro con Hyper-V, vSwitch-ADM externo ASIX sin VLAN. SRV-01 .10 fijo, 4GB/2vCPU, nominal60GB en D:, Server2025 Standard Evaluation Desktop Experience inglés. AD tecno.test/TECNO y DNS A/SRV/PTR funcionan. DHCP Active y relay a .10: ADM lease .20, SOP .80, giaddr .65 y DORA capturado, persistencia tras ciclo WR850N confirmada por operador. .60/.120 son IP antiguas de diagnóstico; revisar reglas ICMP aún dirigidas a ellas. G2 funcional con dosPC, cierre integrado móviles/clientes finales pendiente; G1 tabla/gateway pendiente.

OU TFI2026/Usuarios/Grupos/Equipos y cinco cuentas con grupos sector; ACL NTFS/SMB verificadas en C:\Datos. GPO TFI-Equipos300s y TFI-Usuarios A/S/Z configuradas, clientes todavía sin validar. Política efectiva mínimo12/historial5/complejidad/bloqueo5-15min. IIS C:\TFI\Intranet, localhost/nombre en Server/ADM probado; SOP/móviles pendientes. PTR .10→SRV-01. dcdiag parcial pasó cinco pruebas.

GPO respaldadas dentro/fuera VM. Exportación privada D:\TFI-Respaldos\Exportacion-20261130\SRV-01 con carpetas verificadas; no restauración ensayada, misma unidad D:. Apagado/desconexión general autorizado, no confirmado físicamente; retorno servicios post-export pendiente. SOP temporal puede permanecer apagado. Claves confirmadas en archivo privado fuera del checkout por elección del operador; no inventar claves administrativas/Wi-Fi.

Leer docs/estado.md, docs/retomar-con-equipo.md y sesiones/2026-11-30-preparacion-equipo.md. No repetir creación de bosque/cuentas/shares/GPO. Próximo trabajo con equipo: arranque, DHCP/DNS/hora, unión de clientes compatibles, OU Equipos, cambio inicial, permisos positivos/negativos y gpresult. Pendiente monitoreo, móviles, seguridad AP, .pkt e informe. Publicar documentación no valida lo que falta ni autoriza operar equipos ajenos.

El equipo ya se reunió: usar docs/guia-companeros-ias.md para cada PC/IA, elegir sector, leer adaptador de ipconfig correcto y registrar resultados nuevos sin reconfigurar Server/router. .10 es Server DHCP/DNS, gateways .1/.65. Todavía no se aportaron resultados de sus PC definitivas.
