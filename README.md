# TecnoSoporte · TFI de Redes 2026

Infraestructura **en implementación experimental**: dos LAN /26, un TL-WR850N (R-01) como router, WAN hacia Administración y LAN hacia Soporte. WA830RE como AP-ADM; MW325R como AP-SOP; TL-SF1008D en ADM y switch no administrable SOP añadido según operador, modelo y nuevos enlaces por verificar. Sin Internet, VLAN ni pfSense. **ICMP entre dos PC verificado sin NAT y repetido tras reinicio, con SPI IPv4 off. G1 mantiene cierre formal pendiente por rutas/gateway WAN .10; DHCP/relay verificados con dos PC y DORA; cierre integrado con móviles pendiente.**

**Para compañeros y sus IAs: empezar por [conectar la PC, entender ipconfig y probar](docs/guia-companeros-ias.md).**

![Topología experimental actual](docs/diagramas/topologia-r01.svg)

Leer [estado y próximo paso](docs/estado.md), [registro completo de implementación](sesiones/2026-11-29-migracion-r01.md) y [resultados con su alcance](evidencias/2026-11-29-resultados.md). La publicación registra avances del 28–30/11/2026 y no declara validación final. SRV-01 ya tiene AD/DNS, DHCP/relay activo, usuarios/grupos, shares/ACL, GPO preparadas e IIS probado en ADM. Para la reunión leer [guía del equipo](docs/retomar-con-equipo.md), [accesos](docs/accesos-equipo.md) y [último relevo](sesiones/2026-11-30-preparacion-equipo.md). Ver [sesión Server](sesiones/2026-11-29-server-ad-dhcp.md) y [evidencia de servicios](evidencias/2026-11-29-server-ad-dhcp.md). Ver [pruebas nuevas de routing](evidencias/2026-11-29-routing-verificado.md) y [alta de equipos nuevos](docs/incorporar-dispositivos.md).

La [imagen WAN-WAN anterior](docs/diagramas/topologia-seleccionada.png) y el [registro previo](docs/historial-router-dos-lan-transito.md) se conservan como historia, no instrucciones de montaje actual.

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

DHCP ADM .20–.49 y SOP .80–.109/26, DNS .10, dominio tecno.test/TECNO. Usuarios adm01/adm02 y sop01/02/03; carpetas Administracion/Soporte/Comun, GPO A/S/Z y bloqueo5min preparadas. Clientes definitivos aún deben unirse al dominio y verificar permisos/GPO; móviles, monitoreo, simulación e informe final pendientes. Claves por archivo privado, no en repositorio público. [Respaldos y límites de recuperación](docs/respaldos-recuperacion.md).
