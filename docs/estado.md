# Estado al cierre de sesión — 29/11/2026

Se registra la infraestructura experimental actual; **no se declara reemplazo final validado del diseño previo**. Publicación documental solicitada expresamente por el usuario. Ninguna modificación de equipos se ejecuta por esta actualización.

| Elemento | Estado |
|---|---|
| Topología | R-01 WR850N único router, WAN ADM / LAN SOP; sin tránsito |
| AP-ADM | WA830RE .2/26, AP, DHCP Disable; parámetros persisten según captura y confirmación |
| AP-SOP | MW325R .66/26, LAN/Wi-Fi, DHCP OFF; persistencia informada, seguridad WPA2/AES pendiente explícita |
| Zyxel | Acceso limitado; reemplazado en rol AP por Mercusys; reserva |
| R-01 | LAN .65/26, WAN .1/26 sin NAT en formulario; SPI activo informado; gateway WAN .10 provisional abierto |
| Routing | Éxitos parciales informados; falla SOP→PC-ADM antes de regla; identidades/rutas aún por confirmar |
| Firewall PC-ADM | Regla ICMP TFI-Ping-Soporte creada y habilitada; repetición del ping pendiente |
| G1 | **Pendiente**, sin capturas sin NAT ni prueba final después de reinicio |
| G2 | **Pendiente**, selector relay existe pero no se validaron concesiones ni giaddr |
| Server/AD/DNS/DHCP/IIS/GPO/SMB | Previsto, instalación/funcionamiento no confirmado |
| Packet Tracer / PDF final | Pendientes de coherencia y validación; no binarios finales publicados |

## Retomar exactamente aquí

1. Obtener hostname e ipconfig de ambas PC: dos equipos distintos, ADM Ethernet .60/26 gateway .1 y SOP Wi-Fi TFI-Soporte .120/26 gateway .65. Anonimizar nombres al publicar. Desconectar otras redes/VPN durante medición.
2. Desde SOP ejecutar ping 192.168.50.60 con regla ya creada en ADM. Mantener SPI/firewalls activos.
3. Repetir comunicación en ambos sentidos y capturar IP origen preservada; revisar tabla efectiva, no solo Static Routing vacía.
4. Resolver y documentar gateway WAN .10 provisional. No asumir que Server sea router.
5. Reiniciar R-01 y repetir pruebas/persistencia, sin borrar configuraciones.
6. Verificar WPA2/AES y opciones WPS/IPv6 de Mercusys; no inventar disponibilidad de menús.
7. Solo con prerrequisitos cumplidos, Server y relay hacia .10; G2 necesita ámbitos correctos, opciones y captura.
8. Completar servicios, clientes/móviles, monitoreo, .pkt e informe según etapas 05–14.

Registro detallado: [sesión](../sesiones/2026-11-29-migracion-r01.md), [resultados](../evidencias/2026-11-29-resultados.md), [arquitectura](arquitectura.md). La sesión se dejó en espera para continuar cuando ambas PC estén conectadas; no hay recordatorio programado.
