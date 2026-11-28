# Requisitos y trazabilidad

La referencia académica es [la consigna PDF](../consigna/TFI-Redes-2026.pdf). La extracción TXT es auxiliar, no reemplaza al original.

| Requisito | Resolución elegida | Evidencia de aceptación |
|---|---|---|
| Dos áreas funcionales | Administración y Soporte | Diagrama y escenario |
| Diseño físico/lógico y Packet Tracer | Dos LAN, tránsito, tabla de IP/puertos y simulación | T01, T19 |
| IPv4, subnetting y direcciones críticas | Dos /26 y un /30; IP fijas fuera de pools | Tabla, cálculo y configuración real |
| DHCP automático | Dos ámbitos en .10 y relay en R-SOP | T08/G2 |
| Un switch y PC cableadas | TL-SF1008D y puertos LAN de R-SOP | T01 |
| Dos AP, WPA2/WPA3 y dos móviles | WA830RE y Zyxel, WPA2 AES | T04, T05, T13 |
| Server virtual y AD | SRV-01 en Administración, tecno.test | T06, T07, T09 |
| OU TFI2026, cinco usuarios y dos grupos | Cuentas genéricas y grupos de área | Capturas AD y matriz |
| Permisos y GPO | ACL SMB/NTFS y directivas de seguridad | T10 a T14 |
| Servicio adicional | IIS e intranet | T15 |
| Monitoreo, eventos y Wireshark | Herramientas de Windows y capturas | T16, T17 |
| TCP/IP y TCP/UDP | Explicación ligada a intercambios observados | Defensa y capturas |
| Conectividad y persistencia | Rutas sin NAT, DNS y pruebas tras reinicio | G1, T07, T18 |
| Informe final PDF, diagrama y defensa | Documentación final basada en pruebas | Etapa 14 |

La consigna no obliga a Internet. No incorporar salida externa a este montaje sin decisión nueva y revisión de interfaces ocupadas. Dos LAN son el requisito de diseño elegido para el proyecto; el tránsito no se presenta como un tercer departamento.
