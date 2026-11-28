# Decisiones vigentes

| ID | Decisión | Estado |
|---|---|---|
| D01 | TecnoSoporte con dos áreas, Administración y Soporte | Seleccionada |
| D02 | Dos LAN /26 y tránsito /30 entre routers físicos | Seleccionada; implementación por verificar |
| D03 | TL-WR850N como R-ADM y MW325R como R-SOP, WAN-WAN | Seleccionada; G1 pendiente |
| D04 | TL-SF1008D solo en Administración | Seleccionada |
| D05 | WA830RE como AP-ADM y Zyxel como AP-SOP | Seleccionada; puente/DHCP por verificar |
| D06 | Windows Server virtual con una NIC en Administración | Seleccionada |
| D07 | DHCP central y relay en R-SOP, sin NAT para AD | Seleccionada; G2 pendiente |
| D08 | Sin Internet en el diseño base | Seleccionada |
| D09 | Sin nombres ni asignaciones personales en documentación | Obligatoria |

El reinicio documental reemplaza las variantes anteriores. No quedan como instrucciones vigentes una red plana /27, un único router, NAT en cascada ni un router virtual. El historial Git se conserva como historial, no como guía operativa.

Si el hardware no pasa G1/G2, registrar limitación y pedir una decisión nueva. No cambiar silenciosamente la arquitectura para conseguir un ping. Una decisión nueva debe indicar causa técnica, prueba, impacto en IP/puertos/DHCP/DNS, plan de migración y validaciones afectadas, sin asignaciones personales.
