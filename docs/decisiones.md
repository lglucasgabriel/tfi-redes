# Decisiones y transición experimental

| ID | Decisión | Estado / motivo |
|---|---|---|
| D01 | Dos áreas Administración y Soporte | Conservada |
| D02 | Dos LAN /26; retirar tránsito /30 de la prueba | Cambio autorizado para simplificar a un solo router; aceptación final pendiente |
| D03 | WR850N como R-01, WAN ADM / LAN SOP | En implementación experimental, G1 pendiente |
| D04 | TL-SF1008D único switch externo, ADM | Conservada; switch interno WR850N para SOP |
| D05 | WA830RE AP-ADM; MW325R AP-SOP | Cambio autorizado tras acceso limitado a Zyxel; Zyxel reserva |
| D06 | SRV-01 virtual, una NIC ADM | Previsto; sin instalación confirmada |
| D07 | DHCP central .10, relay R-01 LAN .65 | Menú disponible; G2 pendiente |
| D08 | Sin Internet/NAT entre LAN/VLAN/pfSense | Origen preservado en capturas ICMP de ambos receptores; otros protocolos pendientes |
| D09 | Documentación neutral y sin secretos | Obligatoria |
| D10 | Gateway WAN .10 para aceptar formulario | Provisional observado, no configuración final aprobada; Server no enruta |
| D11 | Publicar avance aun sin cierre G1 | Solicitado expresamente al cerrar sesión; no sustituye evidencia |

La configuración anterior se conserva en [histórico](historial-router-dos-lan-transito.md) y config/plan-red-anterior.json. No ejecutar esa variante ni presentar la nueva como validada. El impacto incluye roles, puertos, tabla IP, diagrama, instrucciones, simulación, cantidad de cables y validador. Migración y recuperación en [relevo](../sesiones/2026-11-29-migracion-r01.md). Respaldos privados de R-01/WA830RE informados; reset Mercusys informado por operador. No restaurar respaldos ni reiniciar a fábrica sin autorización.

## Decisiones posteriores durante las pruebas

- D12: desactivar solo SPI IPv4 de R-01, autorizado tras comprobar ruta ADM correcta y solicitudes ausentes en SOP. ADM→SOP pasó a 4/4; Windows Firewall permanece activo. Es concesión de laboratorio aislado, no configuración para WAN de Internet.
- D13: conservar IP manual de prueba .60/.120 hasta validar DHCP central; alta de otros equipos con IP única y reglas de host acotadas. Desconectar redes domésticas durante mediciones.
- D14: registrar evidencia ICMP sin NAT y repetición tras reboot como avances comprobados; conservar pendiente cierre formal G1 por gateway/tabla y G2 por relay. No declarar servicios instalados.

Detalle posterior: [sesión](../sesiones/2026-11-29-routing-verificado.md), [evidencia](../evidencias/2026-11-29-routing-verificado.md).
