# Requisitos y trazabilidad

La referencia académica es [la consigna PDF](../consigna/TFI-Redes-2026.pdf). La extracción TXT es auxiliar, no reemplaza al original.

| Requisito | Resolución elegida | Evidencia de aceptación |
|---|---|---|
| Dos áreas funcionales | Administración y Soporte | Diagrama y escenario |
| Diseño físico/lógico y Packet Tracer | Dos LAN, un router, tabla de IP/puertos y simulación | T01, T19 |
| IPv4, subnetting y direcciones críticas | Dos /26, sin tránsito /30; IP fijas fuera de pools | Tabla, cálculo y configuración real |
| DHCP automático | Dos ámbitos en .10 y relay en R-01 | T08/G2 |
| Un switch y PC cableadas | SW-ADM TL-SF1008D y SW-SOP no administrable; puertos finales por relevar | T01 |
| Dos AP, WPA2/WPA3 y dos móviles | WA830RE y MW325R, WPA2 AES | T04, T05, T13 |
| Server virtual y AD | SRV-01 en Administración, tecno.test | T06, T07, T09 |
| OU TFI2026, cinco usuarios y dos grupos | Cuentas genéricas y grupos de área | Capturas AD y matriz |
| Permisos y GPO | ACL SMB/NTFS y directivas de seguridad | T10 a T14 |
| Servicio adicional | IIS e intranet | T15 |
| Monitoreo, eventos y Wireshark | Herramientas de Windows y capturas | T16, T17 |
| TCP/IP y TCP/UDP | Explicación ligada a intercambios observados | Defensa y capturas |
| Conectividad y persistencia | Rutas sin NAT, DNS y pruebas tras reinicio | G1, T07, T18 |
| Informe final PDF, diagrama y defensa | Documentación final basada en pruebas | Etapa 14 |

La consigna no obliga a Internet. No incorporar salida externa a este montaje sin decisión nueva y revisión de interfaces ocupadas. Dos LAN son el requisito de diseño elegido para el proyecto; no hay tránsito en la variante experimental.

Estado de aceptación por requisito: [T01–T19 actualizado](14-pruebas-entrega.md) y [evidencias C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Simulación y PDF son entregables pendientes; funcionamiento informado de móviles no sustituye incorporar sus capturas.
