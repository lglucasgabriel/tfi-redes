# TecnoSoporte · TFI de Redes 2026

Infraestructura **en implementación experimental**: dos LAN /26, un TL-WR850N (R-01) como router, WAN hacia Administración y LAN hacia Soporte. WA830RE como AP-ADM; MW325R como AP-SOP; TL-SF1008D en ADM y switch no administrable SOP añadido según operador, modelo/puertos por relevar y funcionamiento confirmado en pruebas. Sin Internet, VLAN ni pfSense. **ICMP sin NAT, DHCP/relay y servicios en clientes comprobados; móviles confirmados por operador. SPI IPv4 off. G1 mantiene cierre formal pendiente por tabla/gateway WAN .10; el conflicto DHCP tiene recuperación informada y causa pendiente.**

**Para compañeros y sus IAs: empezar por [conectar la PC, entender ipconfig y probar](docs/guia-companeros-ias.md).**

**Antes de defender: [Rutina antifallo inicial](docs/rutina-antifallo-inicial.md)** — cableado, orden de arranque, chequeos y recuperación ASIX/SMB, indicando qué ejecutar en cada equipo.

![Topología experimental actual](docs/diagramas/topologia-r01.svg)

Leer [estado y próximo paso](docs/estado.md), [registro inicial de implementación](sesiones/2026-11-29-migracion-r01.md) y [resultados con su alcance](evidencias/2026-11-29-resultados.md). La publicación registra avances del 28–30/11/2026 y no declara validación final. SRV-01 tiene AD/DNS, DHCP/relay, grupos, shares/ACL, GPO y web con pruebas de clientes ADM/SOP; el detalle vigente y sus límites están en estado. Para retomar leer [guía del equipo](docs/retomar-con-equipo.md), [accesos](docs/accesos-equipo.md) y [último relevo](sesiones/2026-11-30-clientes-monitoreo-cierre.md). Ver [sesión Server](sesiones/2026-11-29-server-ad-dhcp.md) y [evidencia de servicios](evidencias/2026-11-29-server-ad-dhcp.md). Ver [pruebas previas de routing](evidencias/2026-11-29-routing-verificado.md) y [alta de equipos nuevos](docs/incorporar-dispositivos.md).

La [imagen WAN-WAN anterior](docs/diagramas/topologia-seleccionada.png) y el [registro previo](docs/historial-router-dos-lan-transito.md) se conservan como historia, no instrucciones de montaje actual.

## Resultado de la reunión y próximo paso

La actualización vigente está en [clientes, móviles, monitoreo e incidentes C01–C20](evidencias/2026-11-30-clientes-monitoreo-cierre.md) y [el relevo de cierre](sesiones/2026-11-30-clientes-monitoreo-cierre.md). Clientes ADM/SOP y móviles completaron pruebas según resultados y confirmaciones del operador; se corrigieron mapeos, se recuperó enlace Hyper-V y capacidad DHCP, se analizó HTTP/SMB con Wireshark y se midieron diez respuestas HTTP200. GPO/DHCP respaldados; exportación de cierre informada como guardada. Causa del conflicto DHCP y límites G1 siguen abiertos. **Faltan .pkt e informe PDF final en el repo.**

## Ruta de trabajo

Seguir las etapas en orden. Cada guía indica requisitos, procedimiento, resultado esperado y punto de detención.

| Etapa | Documento | Resultado que habilita continuar |
|---|---|---|
| 00 | [Preparación y revisión de capacidades](docs/00-preparacion.md) | Modelos, firmware, acceso y capacidades registrados |
| 01 | [Armado físico](docs/01-armado-fisico.md) | Cables etiquetados y LAN separadas |
| 02 | [R-01 y prueba de routing](docs/02-routers.md) | G1: rutas de ida y vuelta sin NAT verificadas |
| 03 | [AP Administración](docs/03-ap-administracion.md) | WA830RE en puente y DHCP apagado |
| 04 | [AP Soporte](docs/04-ap-soporte.md) | MW325R por LAN/Wi-Fi y DHCP apagado |
| 05 | [Virtualización e instalación](docs/05-virtualizacion.md) | Server virtual visible desde las dos LAN |
| 06 | [AD DS y DNS](docs/06-dominio-dns.md) | Dominio y registros internos operativos |
| 07 | [DHCP y relay](docs/07-dhcp-relay.md) | G2: concesiones correctas en las dos LAN |
| 08 | [Usuarios y permisos](docs/08-usuarios-permisos.md) | Cinco cuentas y matriz de acceso aplicada |
| 09 | [Clientes y móviles](docs/09-clientes-moviles.md) | Dominio y SMB desde ambos sectores |
| 10 | [GPO](docs/10-gpo.md) | Políticas aplicadas y comprobadas |
| 11 | [Intranet IIS](docs/11-intranet.md) | Servicio web por nombre desde ambas LAN |
| 12 | [Monitoreo y seguridad](docs/12-monitoreo.md) | Tráfico, eventos y disponibilidad documentados |
| 13 | [Packet Tracer](docs/13-packet-tracer.md) | Simulación coherente con el montaje |
| 14 | [Pruebas y cierre](docs/14-pruebas-entrega.md) | Evidencia real y entrega final |

## Referencias compartidas

- [Arquitectura, IP, rutas y puertos](docs/arquitectura.md).
- [Inventario completo y materiales](docs/inventario.md).
- [Estado vigente y lista de avance](docs/estado.md).
- [Criterios de aceptación de la consigna](docs/requisitos.md).
- [Diagnóstico y recuperación](docs/diagnostico.md).
- [Decisiones vigentes](docs/decisiones.md) y [fuentes oficiales](docs/fuentes.md).
- [PDF original del TFI](consigna/TFI-Redes-2026.pdf).

## Para agentes

Leer [AGENTS.md](AGENTS.md) y usar el [prompt de inicio](prompts/iniciar-agente.md). Las guías son neutrales: no hay nombres de integrantes ni tareas asignadas. No ejecutar configuraciones por el solo hecho de leerlas. Registrar hechos y evidencia mediante las [plantillas](plantillas/resultado.md).

El repositorio se reorganizó desde cero para esta topología. Los informes, imágenes y guías de variantes anteriores no forman parte del contenido vigente. El historial Git se conserva; ningún resultado físico previo se da por demostrado para este diseño.

## Qué puede usar el equipo ahora

DHCP ADM .20–.49 y SOP .80–.109/26, DNS .10, dominio tecno.test/TECNO. Usuarios adm01/adm02 y sop01/02/03; carpetas Administracion/Soporte/Comun, GPO A/S/Z y bloqueo5min con pruebas de clientes informadas. Clientes definitivos ingresaron al dominio y comprobaron permisos/unidades; móviles y monitoreo completados con los límites del registro C01–C20. Simulación e informe final pendientes, HTML gpresult y anexos por reunir. Claves por archivo privado, no en repositorio público. [Respaldos y límites de recuperación](docs/respaldos-recuperacion.md).
