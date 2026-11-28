# Estado y avance

Fecha del reinicio documental: 2026-11-28. Este cambio modifica documentación, no configura equipos físicos.

| Elemento | Estado inicial |
|---|---|
| Diseño de la imagen adjunta | Seleccionado: dos LAN y tránsito WAN-WAN, Zyxel como AP |
| Inventario de red | Informado; revisiones y firmware por relevar |
| PC conectadas | Informado previamente; cotejar cableado con nueva tabla |
| AP y routers | Sin evidencia de configuración válida para este diseño |
| G1 routing sin NAT | Pendiente crítico |
| G2 DHCP remoto | Pendiente crítico |
| Server/VM | Instalación y equipo final sin confirmar en este repositorio nuevo |
| Servicios y clientes | Pendientes de verificación |
| Informe y .pkt de esta arquitectura | Pendientes; no hay binarios finales vigentes |

## Lista de avance sin asignaciones

- [ ] 00 Registrar hardware, firmware, acceso y capacidades.
- [ ] 01 Etiquetar siete cables y separar LAN físicamente.
- [ ] 02 Configurar rutas y aprobar G1 con IP estáticas.
- [ ] 03 Configurar WA830RE y verificar puente tras reinicio.
- [ ] 04 Configurar Zyxel y verificar puente tras reinicio.
- [ ] 05 Instalar Server virtual y verificar acceso desde ambas LAN.
- [ ] 06 Crear dominio y DNS; probar registros A y SRV.
- [ ] 07 Crear dos ámbitos, configurar relay y aprobar G2.
- [ ] 08 Crear cinco usuarios, dos grupos y permisos.
- [ ] 09 Unir clientes y validar dos móviles.
- [ ] 10 Configurar y comprobar GPO.
- [ ] 11 Publicar intranet.
- [ ] 12 Capturar tráfico y medir disponibilidad/eventos.
- [ ] 13 Actualizar y validar Packet Tracer.
- [ ] 14 Completar evidencias, informe PDF y defensa.

## Registro de resultados

Agregar fecha, ID de equipo, versión, acción real, resultado, archivo de evidencia y siguiente paso. No agregar nombres personales ni asignaciones. Estado admitido: pendiente, en curso, aprobado con evidencia, falló, bloqueado por capacidad o no aplicable justificado.
