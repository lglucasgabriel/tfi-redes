# Inventario y roles — prueba R-01

| Equipo | Cantidad | Rol / identificación observada |
|---|---:|---|
| TL-WR850N V3 | 1 | R-01; 3.16.0 0.9.1 v6018.0 Build 190410 Rel.60121n; WAN ADM / LAN SOP |
| TL-SF1008D | 1 | SW-ADM, único switch externo, ocho puertos 10/100 |
| TL-WA830RE V2 | 1 | AP-ADM; 3.14.8 Build 140901 Rel.58502n |
| MW325R(EU) V2.0 | 1 | AP-SOP; 2.2.1 Build 201115 Rel.70272n (4555); antes R-SOP |
| VMG5940-T20K | 1 | Reserva; 2.00(ABMS.1)b1; panel limitado, sin configurar como AP |
| Belkin F7D5301 v1 | 1 | Reserva desconectada |
| Huawei SmartAX MT882 | 1 | Reserva fuera del montaje |
| PC-ADM / PC-SOP | 2 para pruebas | Dos equipos distintos confirmados; ADM Ethernet .60, SOP Wi-Fi .120; pruebas y capturas bidireccionales |
| Adaptador ASIX USB–Gigabit Ethernet | 1 observado | Ethernet de la PC usada para configuración y pruebas ADM |
| HOST-01 y VM SRV-01 | Previstos | Hardware, edición Windows, recursos e instalación por confirmar |
| Móviles | 2 previstos | Validaciones de DHCP/SMB aún pendientes |

No publicar números de serie, MAC de clientes, nombres personales ni claves. Los roles PC-ADM/PC-SOP describen conexión e IP de la prueba, no una persona: la misma PC se utilizó sucesivamente para configurar ambos sectores.

## Materiales y cableado

El montaje de prueba con PC-SOP inalámbrica utiliza cuatro enlaces: PC-ADM–switch, AP-ADM–switch, switch–WAN R-01 y LAN R-01–LAN AP-SOP. Si se incorpora HOST-01, agrega un cable; si PC-SOP pasa a Ethernet, agrega otro. El objetivo completo anterior de tres PC cableadas exige revisar ese agregado, no declarar que la prueba Wi-Fi ya cumple todo el cableado académico.

Ver [tabla de puertos](01-armado-fisico.md). Cat 5e/6 terminado; longitudes y etiquetas físicas por relevar. Los números de puertos de switch indicados son una convención propuesta, no evidencia fotográfica completa.

Usar fuentes correspondientes y verificar etiqueta/polaridad/corriente. WA830RE: 9 V / 0,6 A; MW325R: 5 V / 0,6 A según etiqueta. No intercambiar por semejanza de conector. Switch y R-01 requieren sus fuentes propias. Sin rack/UPS/patch panel obligatorio para esta prueba.
