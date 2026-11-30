# Inicio de pruebas de clientes — 30/11/2026

El operador informó haber conectado un switch adicional no administrable para Soporte. Se aclaró WAN WR850N→SW-ADM y LAN WR850N→SW-SOP, sin unir switches entre sí. Modelo/puertos/conteo final de cables y validación de enlaces todavía pendientes. No se cambió el router por el WR940N V6 de reserva consultado.

Los compañeros ya están presentes y deben probar sus propias PC. Se pidió un Markdown para entregar a sus IAs, explicando DHCP/relay, qué significa cada dirección en ipconfig /all y pruebas iniciales. Se creó [guía de compañeros e IAs](../docs/guia-companeros-ias.md): sectores, automático, adaptador correcto, tabla IPv4/gateway/DNS/DHCP, errores frecuentes, DNS/HTTP/SMB, preparación para unión y matriz permisos/GPO, prompt y reporte.

No se aportaron todavía salidas de las nuevas PC. Últimas leases .20/.80 son históricas observadas, no reservas ni IP a copiar. Server sigue .10 fijo, DHCP central; relay hacia .10 en lado SOP WR850N. Claves siguen privadas según decisión previa. Documento no ejecuta cambios de router/Server ni autoriza operar equipos ajenos. Publicación solicitada en main. El [relevo previo](2026-11-30-preparacion-equipo.md) conserva servicios/respaldos existentes.
