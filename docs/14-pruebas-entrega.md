# 14 Pruebas, evidencias y entrega

Registrar resultados con plantillas/resultado.md. Consultar estado actual y resultados parciales en evidencias/2026-11-29-resultados.md; la evidencia nueva de ICMP sin NAT y reinicio está en [routing verificado](../evidencias/2026-11-29-routing-verificado.md); no equivale a aprobar servicios pendientes. No reemplazar resultado observado por «debería funcionar».

| ID | Acción | Aceptación |
|---|---|---|
| T01 | Revisar cables y puertos de la variante actual | Coinciden con tabla y enlace activo |
| T02 | Relevar revisiones/firmware | Capacidades documentadas sin suposiciones |
| T03/G1 | Tráfico .60 ↔ .120 y capturas | Bidireccional sin NAT ni puente LAN-LAN |
| T04 | Asociar móvil a cada AP | Acceso en su LAN, seguridad y bridge correctos |
| T05 | Reiniciar AP | Gestión, SSID y DHCP apagado persisten |
| T06 | VM y Server | .10/26 accesible desde ambos sectores |
| T07 | DNS A y SRV desde ambas LAN | Nombres y localización del DC correctos |
| T08/G2 | Renovar clientes y móviles | Ámbito correcto y opciones de .10 en ambas LAN |
| T09 | Unir e iniciar sesión en dominio | Cuenta de OU TFI2026 autentica en cliente |
| T10 | adm01 sobre carpetas | Modifica Administración, no accede a Soporte |
| T11 | sop01 sobre carpetas | Modifica Soporte, no accede a Administración |
| T12 | Ambas cuentas sobre Comun | Lectura/creación/modificación permitidas |
| T13 | Dos móviles sobre SMB | Accesos y rechazos según matriz |
| T14 | gpresult y bloqueo | Políticas efectivas verificadas |
| T15 | IIS desde ambos sectores y móviles | Página por IP y nombre |
| T16 | Wireshark | Intercambios identificados y explicados |
| T17 | Disponibilidad, contadores, eventos | Evidencia real con tiempo/interfaz/contexto |
| T18 | Reinicio de routers y Server | Configuración persiste; servicios vuelven a operar |
| T19 | Comparar .pkt, plano y montaje | Direcciones y funciones coherentes |

## Orden de cierre

1. Resolver fallos y repetir solo pruebas afectadas; no ocultar limitaciones de firmware.
2. Completar estado y registro de cambios. Distinguir evidencia física de simulada.
3. Preparar informe técnico con escenario, requisitos, diseño, subnetting, cableado, configuraciones, servicios, seguridad, TCP/IP, resultados, riesgos y conclusión.
4. Insertar imágenes/capturas reales pertinentes, tablas legibles y fuentes oficiales. No hay un informe Word final vigente hasta escribirlo para este montaje y revisar su render.
5. Exportar informe final a PDF, revisar todas las páginas y conservar fuente editable. No subir secretos, datos reales ni evidencia sin revisar.
6. Conservar topología, .pkt revisado, PDF y evidencias necesarias. Respaldos sensibles de routers y Server se guardan fuera del repositorio.

## Defensa sugerida

Explicar las dos LAN y el uso experimental de WAN/LAN del único router; distinguirlo del tránsito histórico. Mostrar una ruta de ida y vuelta, DHCP desde Soporte, resolución DNS y una sesión del dominio. Demostrar permisos permitidos/rechazados, móviles, GPO, intranet y una captura TCP/UDP.

No afirmar que dos SSID crean separación ni que un ping demuestra todos los servicios. Explicar la falta de Internet, los puntos únicos de falla y el alcance de simplificar roles en una VM. Si el hardware impide G1/G2, informar esa condición y acordar la revisión del diseño antes de declarar cumplida la implementación.

## Avance real registrado

T03 tiene ICMP bidireccional entre dos hosts con origen preservado; G1 conserva cierre formal pendiente por tabla efectiva/gateway WAN. T18 se comprobó solo para forwarding tras reiniciar R-01 (resultado informado), no para Server ni toda la infraestructura. Funcionó con SPI IPv4 off, condición que debe incluirse en la defensa. G2 y pruebas de servicios siguen pendientes. Pktmon fue la herramienta nativa usada en esta fase; no se declara realizada T16/Wireshark ni satisfecha la totalidad del monitoreo académico.

## Avance Server, sin cerrar servicios integrados

SRV-01 instalado y renombrado, una NIC .10/26; SOP→Server 4/4 informado, control Server→AP .2 4/4. T07 parcial conseguido: DNS A de Server y SRV LDAP desde ambas LAN por servidor explícito .10. Intranet/PTR, sincronización y DNS recibido por DHCP siguen pendientes. AD interno y NTDS/DNS/Netlogon comprobados; T09 de unión/login de cliente aún pendiente. Rol DHCP autorizado y ámbitos Inactive: T08/G2 no ejecutado todavía. Ver [evidencia S01–S22](../evidencias/2026-11-29-server-ad-dhcp.md).

## Avance vigente30/11

Las secciones anteriores registran estados históricos. G2 funcional con dos PC: leases/opciones, relay/DORA/giaddr y persistencia logrados. T08 integrado con móviles pendiente. T10/T11/T12 solo ACL/configuración, falta acción real con cuentas comunes. T14 GPO preparada y política de dominio efectiva verificada, pero gpresult cliente/bloqueo/mapeos pendientes. T15 HTTP Server/ADM logrado, SOP/móviles pendiente. PTR y dcdiag parcial correctos. Exportación presente sin restauración ensayada; retorno de servicios tras apagado general pendiente. Pktmon fue usado, no se declara Wireshark ejecutado ni todo el monitoreo concluido. [Evidencias F01–F20](../evidencias/2026-11-30-servicios-y-respaldo.md).
