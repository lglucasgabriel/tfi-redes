# Instrucciones para agentes

## Lectura inicial

Leer README.md, docs/estado.md, docs/arquitectura.md, docs/decisiones.md, docs/inventario.md y la etapa correspondiente. La fuente académica es consigna/TFI-Redes-2026.pdf.

## Infraestructura en prueba

- Leer docs/arquitectura.md, docs/estado.md y sesiones/2026-11-29-server-ad-dhcp.md; relevos de migración/routing conservan estados anteriores.
- R-01 WR850N único router: WAN .1/26 ADM, LAN .65/26 SOP. Sin tránsito /30 actual.
- TL-SF1008D único switch externo ADM; WA830RE .2 AP-ADM; MW325R .66 AP-SOP por LAN-LAN, WAN vacía. Zyxel/Belkin/MT882 reserva.
- SRV-01 .10 instalado en Hyper-V del host/PC-ADM .60, vSwitch-ADM ASIX; AD/DNS tecno.test verificados desde ambas LAN. DHCP autorizado Running, ámbitos configurados Inactive; activación/lease ADM pendiente. Relay previsto en R-01 LAN, no en Mercusys. No duplicar ámbitos ni repetir promoción. Contraseñas/DSRM fuera de Git.
- Gateway WAN .10 es concesión provisional abierta, no router válido. No convertirla en recomendación final.
- Sin Internet, VLAN, pfSense ni NAT entre LAN como objetivo. ICMP bidireccional sin NAT capturado y pings repetidos tras reboot; SPI IPv4 off, firewalls Windows on con ICMP limitado. G1 pendiente de cierre formal por tabla efectiva/gateway; G2 pendiente. Distinguir DNS A/SRV ya verificado de DHCP/SMB/GPO/IIS aún no probados. Host .11 es reserva, no dirección aplicada; PC-SOP actual temporal.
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
