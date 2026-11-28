# 03 AP Administración — TL-WA830RE

## Parámetros

| Campo | Valor |
|---|---|
| Identificador | AP-ADM |
| IP fija | 192.168.50.2 |
| Máscara | 255.255.255.192 |
| Gateway de gestión | 192.168.50.1, si admite configurarlo |
| DNS de gestión | .10 cuando esté operativo, si existe ese campo |
| SSID | TFI-Administracion |
| Seguridad | WPA2 Personal / WPA2-PSK, AES |
| DHCP propio | Desactivado explícitamente, no Auto |
| Canal/ancho inicial 2.4 GHz | 1 / 20 MHz |

## Procedimiento

1. Desconectar el equipo del montaje. Conectar una PC directamente por Ethernet y desactivar temporalmente la conexión Wi-Fi de esa PC para evitar otro camino.
2. Identificar revisión y dirección de acceso de etiqueta/manual. El equipo puede no ofrecer DHCP al estar aislado; usar una IP temporal de la subred de gestión actual si hace falta. No asumir la misma IP inicial para todas las revisiones.
3. Acceder con credenciales privadas. Seleccionar modo **Access Point**, guardar y esperar reinicio. No elegir Range Extender.
4. Configurar SSID, WPA2/AES y clave privada de al menos doce caracteres. Apagar WPS/QSS. Ajustar país/región al lugar real si ofrece esa opción.
5. Desactivar DHCP propio y fijar IP .2/26. Guardar; se perderá la sesión al cambiar de subred.
6. Poner la PC de configuración en .60/26 y abrir http://192.168.50.2. Si no admite /26 o no deja fijar IP, registrar la limitación antes de conectarlo.
7. Apagar aislamiento de clientes o red de invitados si bloquean el acceso autorizado a los servicios internos. El control de recursos se implementa en servidor y reglas de red.
8. Conectar Ethernet al switch puerto 3. Solo un uplink, sin repetición Wi-Fi entre áreas.
9. Conectar móvil a TFI-Administracion. Antes de DHCP operativo puede probarse una IP manual libre del sector; no registrar eso como prueba DHCP.
10. Reiniciar AP y comprobar IP, seguridad y persistencia. Registrar evidencia sin clave visible.

Los canales son valores iniciales, no un estudio de cobertura. Ajustar si hay interferencia y anotar el cambio. Pasar PC y móvil a automático al activar DHCP.
