# Estado de implementación — 29/11/2026

**Comunicación ICMP entre dos PC de ambas LAN comprobada sin NAT en los flujos capturados y repetida tras reiniciar R-01.** Funciona con SPI IPv4 desactivado en el router y firewalls Windows activos con reglas ICMP limitadas. No equivale a validar AD, DNS, DHCP ni todos los protocolos.

| Elemento | Estado |
|---|---|
| Topología | R-01 WR850N único router, WAN ADM .1/26 / LAN SOP .65/26; sin tránsito |
| AP-ADM | WA830RE .2/26 al switch ADM; AP, DHCP Disable; persistencia previamente confirmada |
| AP-SOP | MW325R .66/26 por LAN a LAN R-01; WAN vacía, DHCP OFF; cliente Wi-Fi SOP probado |
| PC de prueba | Dos equipos distintos: ADM Ethernet .60/26 gateway .1; SOP Wi-Fi TFI-Soporte .120/26 gateway .65 |
| R-01 | NAT/Full-cone off; **SPI IPv4 desactivado como concesión del laboratorio**; gateway WAN .10 provisional |
| Firewall Windows | Activo; reglas entrantes ICMPv4 tipo 8 limitadas a la otra PC; no apertura global |
| Routing probado | ADM→SOP 4/4 y SOP→ADM 4/4; capturas en ambos receptores conservan IP origen |
| Reinicio R-01 | Tras reconectar SOP al SSID correcto, operador confirmó 4/4 en ambos sentidos; sin segunda captura posterior al reinicio |
| G1 | Evidencia funcional ICMP sin NAT y persistencia conseguida; **cierre formal pendiente** de tabla efectiva y tratamiento del gateway WAN provisional |
| G2 | Pendiente; relay observado en menú, no activado/validado |
| Server/AD/DNS/DHCP/IIS/GPO/SMB | Previstos, instalación y funcionamiento todavía no confirmados |
| Otros pendientes | Seguridad WPA2/AES y WPS disponible en Mercusys; cliente Wi-Fi ADM; Packet Tracer e informe final |

## Próximo paso

1. Conservar configuración funcional y generar respaldo privado actualizado de R-01, que incluya el estado SPI. El respaldo nuevo aún no está confirmado.
2. Registrar tabla de rutas efectiva de R-01 y resolver/documentar la ruta por defecto hacia .10: SRV-01 no es router. La tabla Static Routing vacía no sustituye esa inspección. No volver a introducir gateway cero sin una razón técnica nueva: el formulario ya lo rechazó.
3. Preparar inventario del host, edición, ISO y recursos de la VM SRV-01; revisar [virtualización](05-virtualizacion.md). Cerrar los prerrequisitos de G1 antes de declarar validados servicios dependientes.
4. Implementar y comprobar Server .10/26 con una NIC en ADM, AD/DNS y después DHCP central y relay R-01. G2 sigue abierto.
5. Completar clientes, móviles, permisos, GPO, IIS, monitoreo, simulación y entrega.

Para conectar equipos nuevos consultar [incorporación de dispositivos](incorporar-dispositivos.md). Evidencia nueva: [routing verificado](../evidencias/2026-11-29-routing-verificado.md); secuencia y relevo: [sesión de pruebas](../sesiones/2026-11-29-routing-verificado.md). El [relevo de migración](../sesiones/2026-11-29-migracion-r01.md) es histórico y describe el estado previo a estas pruebas.
