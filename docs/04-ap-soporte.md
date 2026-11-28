# 04 AP Soporte — Zyxel VMG5940-T20K

## Parámetros

| Campo | Valor |
|---|---|
| Identificador | AP-SOP |
| IP fija | 192.168.50.66 |
| Máscara | 255.255.255.192 |
| Gateway de gestión | 192.168.50.65, si admite configurarlo |
| DNS de gestión | 192.168.50.10 cuando esté disponible |
| SSID | TFI-Soporte |
| Seguridad | WPA2 Personal con AES |
| DHCP propio | Desactivado |
| Canal/ancho inicial 2.4 GHz | 11 / 20 MHz |
| Uplink | LAN 1 del Zyxel hacia LAN 2 de R-SOP |
| WAN y DSL | Sin conectar |

## Procedimiento

1. Conectar una PC a LAN del Zyxel de manera aislada. Entrar por la dirección actual observada; conservar acceso y respaldo privado si el equipo es prestado.
2. Registrar versión y firmware del proveedor. No hay confirmación de todos los menús de este modelo: comprobar acceso a LAN, DHCP y Wi-Fi antes de aplicar.
3. Configurar el Wi-Fi principal con el SSID acordado y clave privada. No usar invitados; seleccionar WPA2/AES y apagar WPS.
4. Verificar que la WLAN principal y el puerto LAN elegido pertenezcan al mismo bridge o grupo de interfaces. No modificar agrupaciones sin entender su efecto.
5. Desactivar el servidor DHCP IPv4. No habilitar servicios IPv6 de router/DHCP que introduzcan otra ruta si están presentes; documentar lo aplicado y coordinarlo con el diseño IPv4. No asumir que IPv6 no existe en el firmware.
6. Fijar IP .66/26. Guardar y reconectar con PC temporal .120/26. Probar el panel http://192.168.50.66.
7. Si el firmware no permite DHCP apagado, máscara o puente WLAN-LAN, registrar bloqueo: no afirmar que ya funciona como AP.
8. Conectar C07 LAN-LAN. No activar bridge DSL/WAN como sustituto de un puente LAN-Wi-Fi: es otra función.
9. Asociar móvil y comprobar gestión local, luego acceso al servidor una vez operativo el routing. Validar DHCP desde .10 al llegar a etapa 07.
10. Reiniciar, comprobar persistencia y guardar capturas sin credenciales.

Se puede dejar una segunda banda apagada para simplificar la exposición, si existe y no se utiliza. No suponer capacidades por manuales de otros modelos VMG.
