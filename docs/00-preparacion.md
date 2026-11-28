# 00 Preparación y capacidades

## Objetivo

Confirmar que el hardware pueda ejecutar el diseño antes de invertir tiempo en servicios dependientes. La selección de topología es una decisión; la viabilidad del firmware sigue pendiente.

## Procedimiento

1. Identificar R-ADM, R-SOP, SW-ADM, AP-ADM, AP-SOP, HOST-01, PC-ADM y PC-SOP con etiquetas.
2. Fotografiar modelo y revisión sin publicar claves impresas. Registrar firmware y direcciones actuales de gestión en plantillas/capacidades.md.
3. Encender cada equipo con su fuente correcta. Probar un puerto LAN y entrar a su panel desde una PC conectada directamente y aislada del resto.
4. Mantener inicialmente IPv4 automático para localizar el equipo si su DHCP está activo. Si no lo está, consultar etiqueta/manual e IP previa; no adivinar subredes.
5. Guardar un respaldo privado si lo permite. No publicar exportaciones sin inspeccionarlas y no resetear equipos en uso.
6. Comprobar en ambos routers: IP LAN editable /26, WAN estática /30, rutas estáticas vía WAN, capacidad de desactivar NAT o excluir ambas LAN, reglas de entrada desde tránsito y retorno.
7. Comprobar específicamente en R-SOP relay DHCP desde LAN a 192.168.50.10, conservando identificación de subred LAN.
8. Comprobar WA830RE en modo Access Point, y Zyxel con Wi-Fi puenteado a LAN, DHCP apagable e IP de gestión editable /26.

## Qué no constituye prueba

La existencia de un menú Static Routing no prueba que se permita tráfico WAN-LAN sin NAT. Un manual de otra revisión no prueba una capacidad. Un ping al propio router no prueba el acceso a la LAN detrás de él.

## Criterio para continuar

Registrar las opciones reales y sus capturas. Se puede preparar cableado y AP por separado, pero no declarar el sistema integrado hasta aprobar G1 y G2. Si falta una función, documentar equipo/firmware, menú revisado y limitación. No reemplazar el diseño por otro sin decisión explícita.

No usar DMZ, reenvío de muchos puertos o firewall globalmente apagado como sustituto del enrutamiento. Microsoft no da soporte a AD sobre NAT; ver docs/fuentes.md.
