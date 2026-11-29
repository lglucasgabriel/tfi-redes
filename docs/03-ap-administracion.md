# 03 AP-ADM — WA830RE V2

Firmware observado: 3.14.8 Build 140901 Rel.58502n. Preparado aislado por Ethernet, con respaldo privado previo. Acceso original 192.168.0.254; PC temporal .0.10/24 sin gateway/DNS. tplinkrepeater.net no sustituyó la necesidad de IP compatible.

## Aplicado y comprobación

| Ajuste | Valor |
|---|---|
| Operation Mode | Access Point, antes Range Extender |
| IP estática / máscara | 192.168.50.2 / 255.255.255.192 |
| Gateway de gestión configurado | 192.168.50.1 |
| SSID | TFI-Administracion |
| Canal / ancho | 1 / 20 MHz |
| Modo | 11bgn mixed |
| Seguridad | WPA2-PSK, AES; clave privada, configuración confirmada por operador |
| WPS | Desactivado, confirmado por operador |
| DHCP | Disable, confirmado por operador tras reinicio |

Tras cambio IP y reinicio, PC aún estaba en .0.10: el panel .50.2 no respondía. Al cambiar Ethernet a .50.60/26 sin gateway/DNS se recuperó. Captura posterior al reinicio confirma AP, .2/26, SSID, canal 1 y 20 MHz. Wireless Rate mostró 130 Mbps; no exigir 300 Mbps ni confundir tasa radio con rendimiento real.

El equipo volvió a encender luces tras revisar alimentación; no se estableció una avería. PC en switch ADM con .120 no accedía al panel; al pasar a .60 se recuperó. Ping ADM → .2: 4/4, <1 ms, TTL 64.

Uplink Ethernet al switch ADM; no a Soporte. Falta asociación/seguridad de cliente ADM y validaciones integradas DHCP/servicios. La preparación y persistencia de parámetros no equivalen a G1/G2.
