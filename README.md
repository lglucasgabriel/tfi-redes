# TecnoSoporte · TFI de Redes 2026

Documentación operativa para una empresa simulada con **dos LAN distintas**, Administración y Soporte, y **una tercera subred de tránsito entre dos routers físicos**. Se trabaja con el inventario disponible, sin VLAN ni pfSense. El diseño base no incluye Internet.

![Topología seleccionada](docs/diagramas/topologia-seleccionada.png)

La imagen fija el diseño elegido; no demuestra que el firmware de los routers ya permita implementarlo. El proyecto está en preparación. La primera etapa comprueba routing sin NAT y DHCP relay antes de depender de ellos para los servicios del dominio.

## Ruta de trabajo

Seguir las etapas en orden. Cada guía indica requisitos, procedimiento, resultado esperado y punto de detención.

| Etapa | Documento | Resultado que habilita continuar |
|---|---|---|
| 00 | [Preparación y revisión de capacidades](docs/00-preparacion.md) | Modelos, firmware, acceso y capacidades registrados |
| 01 | [Armado físico](docs/01-armado-fisico.md) | Cables etiquetados y LAN separadas |
| 02 | [Routers y tránsito](docs/02-routers.md) | G1: rutas de ida y vuelta sin NAT verificadas |
| 03 | [AP Administración](docs/03-ap-administracion.md) | WA830RE en puente y DHCP apagado |
| 04 | [AP Soporte](docs/04-ap-soporte.md) | Zyxel en puente y DHCP apagado |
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
- [Estado inicial y lista de avance](docs/estado.md).
- [Criterios de aceptación de la consigna](docs/requisitos.md).
- [Diagnóstico y recuperación](docs/diagnostico.md).
- [Decisiones vigentes](docs/decisiones.md) y [fuentes oficiales](docs/fuentes.md).
- [PDF original del TFI](consigna/TFI-Redes-2026.pdf).

## Para agentes

Leer [AGENTS.md](AGENTS.md) y usar el [prompt de inicio](prompts/iniciar-agente.md). Las guías son neutrales: no hay nombres de integrantes ni tareas asignadas. No ejecutar configuraciones por el solo hecho de leerlas. Registrar hechos y evidencia mediante las [plantillas](plantillas/resultado.md).

El repositorio se reorganizó desde cero para esta topología. Los informes, imágenes y guías de variantes anteriores no forman parte del contenido vigente. El historial Git se conserva; ningún resultado físico previo se da por demostrado para este diseño.
