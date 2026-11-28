# 02 Routers y enlace de tránsito

## Alcance

Configurar routing entre dos LAN por un tránsito WAN-WAN. WAN es el nombre físico de la interfaz: aquí no conecta Internet. Los puertos LAN internos de cada router se mantienen en el bridge de su propia área.

## R-ADM TL-WR850N

1. Entrar desde PC-ADM conectada por LAN, inicialmente aislado del otro router. Anotar revisión, firmware y opciones disponibles.
2. Configurar LAN 192.168.50.1, máscara 255.255.255.192. Guardar; el panel cambiará de dirección.
3. Poner temporalmente PC-ADM en .60/26, gateway .1, sin DNS hasta que exista el servidor. Reabrir http://192.168.50.1.
4. Desactivar DHCP propio. Configurar WAN estática .129, máscara 255.255.255.252. No seleccionar PPPoE ni clonación de MAC para el tránsito.
5. No hace falta ruta por defecto. Si el formulario exige gateway WAN o rechaza /30, registrar restricción y detener esta configuración, sin introducir un gateway inventado.
6. Agregar ruta 192.168.50.64, máscara 255.255.255.192, siguiente salto 192.168.50.130 por WAN.
7. Desactivar NAT entre las redes internas o aplicar una exclusión comprobable. Si solo permite NAT obligatorio, G1 no puede aprobarse para el objetivo de dominio.
8. Preparar reglas dirigidas desde Soporte a Administración y respuestas. Para prueba inicial permitir ICMP exclusivamente entre las subredes del laboratorio; si el router limita gestión por WAN, tratarla por separado del forwarding.
9. Apagar la radio Wi-Fi del router para que el AP dedicado sea el acceso previsto. Guardar y comprobar persistencia.

## R-SOP Mercusys MW325R

1. Entrar desde PC-SOP conectada por LAN y configurar LAN .65/26. Guardar.
2. Poner PC-SOP en .120/26, gateway .65; DNS .10 cuando esté operativo.
3. Apagar DHCP propio. Configurar WAN estática .130/30; aplicar el mismo criterio de gateway y limitaciones que en R-ADM.
4. Agregar ruta 192.168.50.0, máscara 255.255.255.192, siguiente salto .129 por WAN.
5. Desactivar/excluir NAT entre LAN, comprobar reglas de forwarding y retorno; no confundir con port forwarding.
6. Apagar su Wi-Fi para utilizar AP-SOP como acceso dedicado. Guardar y comprobar persistencia.
7. Confirmar que existe DHCP relay aplicable a la LAN .65 con destino .10. Todavía no inventar un servidor local como reemplazo.

Los nombres de los menús dependen del firmware. Registrar la ruta de menú observada. La documentación oficial citada no sustituye estas comprobaciones; no se presupone que exista un botón NAT Off o DHCP Relay en todas las revisiones.

## Conectar y comprobar G1

1. Unir C05 WAN-WAN.
2. Probar .129 ↔ .130 desde diagnósticos de routers o desde clientes con reglas de gestión apropiadas.
3. Desde .60 probar .65 y .120; desde .120 probar .1 y .60. Permitir ICMP de prueba en los firewalls de las PC limitado al laboratorio.
4. Revisar tablas de rutas, ARP y recorrido: ida y vuelta por las dos WAN, sin otro enlace LAN-LAN.
5. Capturar tráfico en PC-ADM mientras PC-SOP genera una prueba: el origen debe seguir siendo .120, no .129 ni .130. Repetir en sentido contrario con origen .60.
6. Registrar resultado y captura. Un ping a una interfaz no prueba forwarding; demostrar llegada al host remoto. Si ICMP no se permite por política, usar un servicio de prueba autorizado y capturarlo.

**G1 aprobado:** hosts de ambas LAN se comunican bidireccionalmente, conservan IP de origen y usan las rutas previstas. Hasta entonces no basar la instalación del dominio en comunicación entre áreas.

Si hay NAT obligatorio, bloqueo WAN-LAN no configurable o ruta inoperante, registrar bloqueo del hardware. No usar DMZ ni una batería de port forwards para declarar resuelto AD. El proyecto documental puede continuar, pero el montaje elegido requiere nueva decisión sobre el equipo que enruta.
