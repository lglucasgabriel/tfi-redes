# Arquitectura y parámetros comunes

## Segmentos

| Segmento | Red | Máscara | Hosts útiles | Broadcast |
|---|---|---|---|---|
| Administración | 192.168.50.0/26 | 255.255.255.192 | .1 a .62 | .63 |
| Soporte | 192.168.50.64/26 | 255.255.255.192 | .65 a .126 | .127 |
| Tránsito | 192.168.50.128/30 | 255.255.255.252 | .129 y .130 | .131 |

Son dos LAN de usuarios y una subred adicional de tránsito. /26 deja seis bits de host: 64 direcciones, 62 útiles. /30 deja dos bits: cuatro direcciones, dos útiles. Las redes no se solapan y pertenecen al bloque privado 192.168.50.0/24.

## Interfaces y direcciones

| Equipo/interfaz | Dirección | Gateway / siguiente salto |
|---|---|---|
| R-ADM TL-WR850N LAN | 192.168.50.1/26 | Ruta a Soporte por .130 |
| R-ADM WAN | 192.168.50.129/30 | Sin default de Internet |
| R-SOP MW325R LAN | 192.168.50.65/26 | Ruta a Administración por .129 |
| R-SOP WAN | 192.168.50.130/30 | Sin default de Internet |
| AP-ADM WA830RE | 192.168.50.2/26 | .1 si admite gateway de gestión |
| AP-SOP Zyxel | 192.168.50.66/26 | .65 si admite gateway de gestión |
| SRV-01 VM | 192.168.50.10/26 | .1; DNS propio .10 |
| HOST-01 | 192.168.50.11/26 | .1; DNS .10 cuando esté instalado |
| PC-ADM temporal de montaje | 192.168.50.60/26 | .1 |
| PC-SOP temporal de montaje | 192.168.50.120/26 | .65 |
| Clientes Administración | .20 a .49 | DHCP, gateway .1, DNS .10 |
| Clientes Soporte | .80 a .109 | DHCP, gateway .65, DNS .10 |

Las IP temporales .60 y .120 están fuera de los pools. Pasar los clientes a DHCP solo cuando estén activos los ámbitos y relay. No asignar .129/.130 a clientes ni crear un ámbito DHCP para el tránsito.

## Rutas estáticas obligatorias

| Router | Destino | Máscara | Next hop | Interfaz |
|---|---|---|---|---|
| R-ADM | 192.168.50.64 | 255.255.255.192 | 192.168.50.130 | WAN/tránsito |
| R-SOP | 192.168.50.0 | 255.255.255.192 | 192.168.50.129 | WAN/tránsito |

Las redes directamente conectadas no necesitan rutas estáticas. No se requiere default route para comunicar estas tres subredes. Si un asistente exige un gateway WAN o rechaza la máscara /30, no inventar valores: registrar la restricción del firmware antes de continuar.

## Servicios

Dominio `tecno.test`, NetBIOS `TECNO`, controlador `SRV-01`. OU `TFI2026`, sub-OU Usuarios, Grupos y Equipos. Cinco cuentas genéricas: adm01, adm02, sop01, sop02, sop03. Grupos globales de seguridad GG_Administracion y GG_Soporte.

SMB: Administracion, Soporte y Comun. IIS: intranet.tecno.test → .10. DHCP: dos ámbitos y relay en la interfaz LAN .65 de R-SOP hacia .10. DNS de todos los clientes .10; no se configura DNS público como alternativo.

Los AP puentean Wi-Fi y LAN dentro de su sector, con DHCP apagado. La separación física se conserva al no conectar sus LAN entre sí; el acceso entre redes ocurre por routing y reglas explícitas.
