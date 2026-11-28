# Instrucciones para agentes

## Lectura inicial

Leer README.md, docs/estado.md, docs/arquitectura.md, docs/decisiones.md, docs/inventario.md y la etapa correspondiente. La fuente académica es consigna/TFI-Redes-2026.pdf.

## Diseño elegido

- Dos LAN: Administración `192.168.50.0/26`, Soporte `192.168.50.64/26`.
- Tránsito `192.168.50.128/30`, WAN del TL-WR850N a WAN del MW325R.
- WR850N es R-ADM; MW325R es R-SOP; TL-SF1008D es el switch de Administración.
- WA830RE es AP-ADM; Zyxel VMG5940-T20K es AP-SOP. Belkin y MT882 son reserva sin conexión.
- Server virtual SRV-01 en Administración, dominio tecno.test y DHCP central con relay en R-SOP.
- No Internet, VLAN, pfSense, NAT entre LAN ni otro cable LAN a LAN entre los routers.
- La selección está acordada; la viabilidad del firmware NO está verificada. Respetar G1 y G2. No convertir una limitación en una configuración supuesta.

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
