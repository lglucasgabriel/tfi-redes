# Instrucciones para agentes

## Lectura inicial

Leer README.md, docs/estado.md, docs/arquitectura.md, docs/decisiones.md, docs/inventario.md y la etapa correspondiente. La fuente académica es consigna/TFI-Redes-2026.pdf.

## Infraestructura en prueba

- Leer docs/arquitectura.md, docs/estado.md y sesiones/2026-11-30-preparacion-equipo.md y docs/retomar-con-equipo.md; relevos anteriores conservan estados históricos.
- R-01 WR850N único router: WAN .1/26 ADM, LAN .65/26 SOP. Sin tránsito /30 actual.
- TL-SF1008D switch ADM y switch no administrable SOP añadido según operador, modelo/pruebas por relevar; WA830RE .2 AP-ADM; MW325R .66 AP-SOP por LAN-LAN, WAN vacía. Zyxel/Belkin/MT882 reserva.
- SRV-01 .10 fijo en Hyper-V del host/PC-ADM ahora DHCP .20, vSwitch-ADM ASIX. SOP tiene clientes definitivos probados; .80 temporal es histórica. DHCP/relay activos, DORA/giaddr .65 capturados, persistencia confirmada; no repetir creación. AD/DNS/PTR, cuentas/grupos, NTFS/SMB, GPO e IIS configurados; accesos alumno, comportamiento GPO y HTTP SOP/móviles comprobados con los límites del registro C01–C20. Contraseñas/DSRM en archivo privado fuera del checkout por elección expresa del operador.
- Gateway WAN .10 es concesión provisional abierta, no router válido. No convertirla en recomendación final.
- Sin Internet, VLAN, pfSense ni NAT entre LAN como objetivo. ICMP bidireccional sin NAT capturado y pings repetidos tras reboot; SPI IPv4 off, firewalls Windows on con ICMP limitado. G1 pendiente de cierre formal por tabla efectiva/gateway; G2 clientes/móviles probado, seguimiento de conflictos DHCP y anexos pendientes. Distinguir capturas observadas, pruebas informadas y HTML gpresult generado todavía no inspeccionado. Host .11 es reserva, no dirección aplicada; clientes SOP definitivos ya incorporados.
- El diseño anterior y su PNG son históricos. Publicar avances no equivale a aceptar arquitectura final.

## Documentación neutral

No introducir nombres de personas, asignaciones de tareas, cuentas personales ni contraseñas. Usar identificadores de equipos y cuentas genéricas del escenario. Las plantillas no llevan campos de responsable personal. No copiar conversaciones privadas ni razonamiento interno.

## Antes de actuar

Verificar autorización para el equipo concreto, acceso y estado actual. Leer primero los cambios remotos y `git status`. Trabajar por rama `codex/<tarea>`; no pisar cambios ajenos ni forzar main. El repo no autoriza a operar equipos de terceros ni cambios de credenciales.

Configurar dispositivos aislados cuando haya DHCP o IP de gestión por cambiar. No resetear equipos prestados/en uso ni cambiar firmware para eludir una limitación sin autorización. No activar DHCP del laboratorio en una LAN doméstica/institucional ajena. No desactivar firewalls globalmente ni usar DMZ o reenvío masivo de puertos como sustituto de routing sin NAT.

## Evidencia y cambios

Separar diseño elegido, procedimiento escrito, configuración informada, configuración observada y prueba verificada. No marcar una etapa aprobada sin resultado y evidencia. No afirmar que Packet Tracer valida capacidades del hardware doméstico.

Si G1 falla, registrar revisión/firmware y limitación, detener servicios dependientes y solicitar una decisión técnica. No pasar silenciosamente a una LAN, WAN-LAN en cascada o pfSense. Si falta relay, no encender DHCP local ni agregar otra NIC al controlador sin rediseño explícito.

No publicar claves Wi-Fi, contraseñas, DSRM, tokens, exportaciones sin revisar, capturas con secretos ni discos de VM. Los scripts son de consulta; revisar parámetros antes de ejecutar. Evidencia de tráfico debe anonimizarse cuando sea necesario.

Al finalizar, actualizar docs/estado.md con hechos, registrar pruebas y un relevo en sesiones/. Confirmar qué quedó local, en commit y publicado. La memoria no se comparte automáticamente: el contexto compartido son los archivos y sus versiones.

## Cierre operativo 30/11

Usar IP de concesión actual, no reglas/comandos anclados a .60/.120 sin revisión. GPO y exportación VM privadas documentadas; no restauración comprobada. Contraseñas comunicadas en conversación no se vuelcan a Git: operador eligió archivo privado al confirmar que repo es público. Documentar identidad/uso sin valores secretos. No importar copia del DC junto al original. PC definitivas ya probadas; priorizar estado y último relevo de clientes/monitoreo/cierre, sin repetir lo ya creado.

## Compañeros e IAs de clientes

Leer docs/guia-companeros-ias.md. El equipo ya está reunido, SW-SOP adicional conectado informado; modelo/puertos pendientes, clientes nuevos ya probados según último relevo. WR940N V6 no sustituyó WR850N. Una IA de compañero debe guiar solo su PC, interpretar adaptador correcto de ipconfig y coordinar cambios de Server/router; no reconfigurar infraestructura por errores de cliente. No asumir leases fijas .20/.80 ni unión al dominio por sufijo DHCP. El conteo de cables actual está por relevar, no mantener cuatro como cifra actual.

## Estado posterior: clientes, monitoreo y respaldo de cierre

Las frases de preparación anteriores son históricas. Priorizar docs/estado.md, CONTEXTO.md y sesiones/2026-11-30-clientes-monitoreo-cierre.md. Clientes adm01/02 y sop01/02, permisos/mapeos/bloqueo y móviles probados según evidencia/confirmaciones; HTTP/SMB capturado y disponibilidad10/10. Actualizar sin nombres personales, MAC de clientes ni secretos. No afirmar lectura de HTML gpresult que solo se generó.

DHCP SOP se agotó por6Active+24Declined; se limpiaron solo BadLeases y volvió a24libres/6ocupadas. Retorno USB Ethernet con Wi-Fi off estable informado, causa exacta no probada. No atribuir IP manual/VMware/puente sin evidencia. Exportación de cierre guardada según operador, no inspeccionada/restaurada. .pkt/PDF y cierre formal G1 pendientes. Bloqueo de IP fue solo instrucción, no regla aplicada confirmada.

## Prioridad03/12/2026

Guía actual: docs/guia-completa-desde-cero.md (desde raíz). SW-SOP identificado TL-SF1005DV14;8cables según topología final suministrada. TFI aprobado con8 informado. Drive autorizado con materiales/copiaDC; no inspección/restauración verificada. Imagen incluye rótulos originales por pedido expreso, prosa genérica sin nuevos secretos. Registros anteriores conservados como históricos; sus pendientes de modelo/entrega no prevalecen. No cerrar limitaciones técnicas por aprobación académica.
