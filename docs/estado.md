# Actualización03/12/2026

TFI **aprobado con8**, informado por autor. [Guía integral](guia-completa-desde-cero.md), [Packet Tracer](practicas-packet-tracer.md), [servidor/materiales](servidor-compartido.md).

SW-SOP identificado TL-SF1005DV14.0 por etiqueta; montaje final con dosclientes ADM LAN, unSOP LAN yotroSOP Wi-Fi,8cables contando host/VM una vez. Simulación ajustada/practicada posteriormente; documentación/pruebas/copia de servidor enlazadas enDrive según autor, no inspeccionadas remotamente aquí.

gpresult de usuario revisado posteriormente para informe; no prueba completa de TFI-Equipos en todos. Persisten tabla/gateway WAN.10 provisional, causa raíz de conflictos USB/DHCP, controles AP-SOP no completamente observados y restauración aislada no probada. Aprobación académica no cierra esas cuestiones.

## Registro histórico30/11 (pendientes de entrega de esa fecha no son estado actual)

# Estado de implementación — cierre de pruebas del 30/11/2026

**Clientes de dominio, permisos, unidades, intranet y móviles probados; monitoreo y captura analizados; respaldo actualizado informado.** El informe PDF y el .pkt no están entregados en este repositorio. Se conservan limitaciones de routing/firmware y seguimiento del conflicto DHCP: no declarar cumplimiento total sin revisar la consigna y los pendientes.

Fuente vigente: [evidencias C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md) y [último relevo](../sesiones/2026-11-30-clientes-monitoreo-cierre.md). Las sesiones anteriores son históricas.

**Actualización posterior:** reapareció falta de ARP externo de VM y fallo de reconexión SMB; después de recuperación ASIX y comprobaciones, TCP445 se estableció y S:/Z: volvieron a abrir según operador. Sin cambios de permisos ni bloqueo IP. Causa de recurrencia sin confirmar. Ver [R01–R10](../evidencias/2026-11-30-recuperacion-smb.md) y usar [Rutina antifallo inicial](rutina-antifallo-inicial.md) antes de la defensa.

| Elemento | Estado confirmado / alcance |
|---|---|
| Red | WR850N WAN .1 ADM / LAN .65 SOP, /26; forwarding real; sin VLAN, NAT off/SPI IPv4 off; Windows Firewall activo |
| Cableado | SW-ADM y SW-SOP no administrable operativo por confirmación; modelo/puertos/número de cables final por registrar. Sin enlace directo entre switches de sectores |
| Hyper-V | vSwitch-ADM externo ASIX compartido, VM Untagged. Reinicio ASIX del host recuperó ARP externo de VM y HTTP SOP; switch ADM reincorporado con éxito |
| Server | .10/26 fijo, gateway .1, DNS .10; Server2025 Standard Evaluation Desktop Experience; 4GB/2vCPU/60GB nominal |
| AD/DNS | tecno.test/TECNO, OU TFI2026, cinco cuentas y dos grupos; A/SRV/PTR previos y login de clientes ADM/SOP reales |
| Cuentas probadas | adm01/adm02 y sop01/sop02; sop03 creada, sin prueba individual informada |
| DHCP | .20–.49 ADM / .80–.109 SOP, DNS .10, sufijo tecno.test, 8h; relay .65→.10; clientes y móviles funcionaron. Leases no son reservas |
| Incidente DHCP | 6 Active +24 BAD_ADDRESS llenaron SOP; limpieza solo rechazadas dejó24 libres y6 ocupadas. Cliente Ethernet .84 y Wi-Fi desconectado, retorno estable informado; causa exacta pendiente |
| Archivos | NTFS/SMB acotados; acciones reales de crear/editar/borrar en sector/Comun y rechazo del sector ajeno confirmadas |
| GPO | A:/Z: ADM y S:/Z: SOP tras reseleccionar grupos en targeting; bloqueo300s informado realizado; gpresult HTML generado, contenido completo no recibido |
| IIS | Intranet por nombre desde clientes ADM/SOP y móviles informada; Wireshark GET/200 y CSV10/10 HTTP200 comprobados |
| Móviles | Android/iPhone, uno por sector, pruebas DHCP/web/SMB completadas según operador; adjuntos individuales aún fuera del repo |
| Monitoreo | Perfmon CPU/memoria/red adjunto; Pktmon6913 paquetes convertido y analizado con Wireshark4.6.10; límites512 bytes y duplicación de componentes |
| Disponibilidad | Diez peticiones HTTP200 en18s entre primera/última, media27.3ms, mínimo6/máximo134; no uptime continuo ni RTT de ping |
| Eventos | NTDS/DNS/Netlogon/DHCPServer/W3SVC Running; agotamiento DHCP detectado y corregido; DNS externo sin Internet; KDC7/NTLM por correlacionar |
| Respaldo nuevo | GPO/DHCP en C:\TFI\Respaldos\Cierre-20261130-150055 comprobados por salida. Exportación de cierre informada guardada; copia al host/listado final/restauración no inspeccionados |
| Entrega | .pkt e informe PDF final pendientes de recepción/creación, evidencias de compañeros por reunir y revisar |

## Qué falta realmente

1. Entrega: simulación Packet Tracer, informe técnico PDF y fotos/puertos actuales; comprobar requisitos de equipos cableados y dos AP/móviles frente a consigna.
2. Conservar/exportar capturas revisadas y HTML gpresult de usuario y equipo; generación de HTML no demuestra por sí sola sus listados.
3. Verificar destino completo de exportación nueva y copia de GPO/DHCP fuera de VM; copias en D: no protegen contra pérdida de D:. No se probó restauración aislada.
4. Seguir conflictos DHCP si vuelven: no atribuir definitivamente a VMware, puente o IP fija sin evidencia. Registro de6 Active/24 Declined y recuperación conservado.
5. Cierre formal G1: tabla de rutas efectiva y gateway WAN .10 provisional. SRV-01 no es router. Revisar WPS/seguridad pendiente AP-SOP y opción separada de bloqueo de Administrator.
6. KDC7 y uso NTLM requieren análisis contextual; HTTP de demostración sin TLS y concentración de roles son riesgos reconocidos.

No falta recrear el servidor ni repetir las pruebas de compañeros ya confirmadas. No hay prueba ejecutada del bloqueo temporal por IP ni del nuevo reinicio de router propuesto para ensayo.

## Retomar sin perder configuración

Usar [guía de retorno](retomar-con-equipo.md) y [diagnóstico](diagnostico.md). WAN R-01→SW-ADM; ASIX host y WA830RE al mismo SW-ADM; LAN R-01→SW-SOP y AP-SOP por LAN. No mover ASIX a Soporte para administrar el router. No tocar Default Switch/WSL ni recrear el bosque. Claves en [canal privado](accesos-equipo.md), nunca en Git.
