# Capturas revisadas

Capturas aportadas por el operador y revisadas visualmente en la sesión. Selección sin contraseñas, PIN, números de serie ni datos de clientes. Contienen IP/MAC de dispositivos del laboratorio. No constituyen aprobación G1/G2. La secuencia incluye estados anteriores, identificados explícitamente.

## 01-r01-relay-disponible

R-01: selector Relay y Remote Server Address, sin configurar; LAN anterior .1 en esta inspección.

![R-01: selector Relay y Remote Server Address, sin configurar; LAN anterior .1 en esta inspección.](capturas/01-r01-relay-disponible.png)

## 02-r01-modo-router

R-01: Router Current mode.

![R-01: Router Current mode.](capturas/02-r01-modo-router.png)

## 03-r01-lan-65

R-01: LAN .65/26, DHCP local apagado.

![R-01: LAN .65/26, DHCP local apagado.](capturas/03-r01-lan-65.png)

## 04-r01-wan-provisional

R-01: WAN .1/26, gateway/DNS .10 provisional, NAT off en formulario reabierto; no valida ausencia de NAT en tráfico.

![R-01: WAN .1/26, gateway/DNS .10 provisional, NAT off en formulario reabierto; no valida ausencia de NAT en tráfico.](capturas/04-r01-wan-provisional.png)

## 05-r01-static-routing

R-01: Static Routing vacía, no tabla efectiva de rutas.

![R-01: Static Routing vacía, no tabla efectiva de rutas.](capturas/05-r01-static-routing.png)

## 06-ap-adm-persistencia

AP-ADM: Status tras reinicio, .2/26, modo AP, SSID/canal/ancho. No muestra clave ni acredita DHCP/seguridad por sí solo.

![AP-ADM: Status tras reinicio, .2/26, modo AP, SSID/canal/ancho. No muestra clave ni acredita DHCP/seguridad por sí solo.](capturas/06-ap-adm-persistencia.png)

## 07-ap-sop-dhcp-off

AP-SOP: DHCP OFF; pool visible no significa concesiones activas.

![AP-SOP: DHCP OFF; pool visible no significa concesiones activas.](capturas/07-ap-sop-dhcp-off.png)

## 08-ap-sop-lan-inicial

AP-SOP: antes del cambio, LAN Auto .1.1/24; interfaz de administración real, no configuración final .66.

![AP-SOP: antes del cambio, LAN Auto .1.1/24; interfaz de administración real, no configuración final .66.](capturas/08-ap-sop-lan-inicial.png)

## 09-perfmon-servidor y 10-http-get-200

Capturas revisadas del cierre30/11, incorporadas sin edición de imagen. Perfmon muestra CPU/memoria/red y escalas; HTTP muestra GET/200 SOP .81 a SRV-01 .10 y404 favicon. No contienen nombres personales ni claves visibles; sí IP/MAC de infraestructura y datos de navegador. Capturas SMB con rutas personales y registros4199/MAC de cliente no se publican en bruto. [Interpretación y límites](2026-11-30-clientes-monitoreo-cierre.md).
