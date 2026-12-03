# Inventario final de referencia03/12/2026

SW-SOP: **TL-SF1005DV14.0,5puertos10/100,noadministrable**, identificado por foto. SW-ADM TL-SF1008D,8puertos10/100; R-01WR850NV3; AP-ADM WA830REV2; AP-SOP MW325R(EU)V2.

Host conVM, dosclientesADM LAN, unclienteSOP LANUSB, otroWi-Fi y móviles.8cables según distribución final, sin cable extra VM. PC-PT representa portátiles según acuerdo del autor. Números exactos de bocas/longitudes/certificación no registrados.

## Historial de inventario

# Inventario y roles — prueba R-01

| Equipo | Cantidad | Rol / identificación observada |
|---|---:|---|
| TL-WR850N V3 | 1 | R-01; 3.16.0 0.9.1 v6018.0 Build 190410 Rel.60121n; WAN ADM / LAN SOP |
| TL-SF1008D | 1 | SW-ADM, ocho puertos 10/100 |
| Switch no administrable SOP | 1 informado | Agregado por operador; modelo/puertos/enlaces y pruebas por registrar |
| TL-WA830RE V2 | 1 | AP-ADM; 3.14.8 Build 140901 Rel.58502n |
| MW325R(EU) V2.0 | 1 | AP-SOP; 2.2.1 Build 201115 Rel.70272n (4555); antes R-SOP |
| VMG5940-T20K | 1 | Reserva; 2.00(ABMS.1)b1; panel limitado, sin configurar como AP |
| Belkin F7D5301 v1 | 1 | Reserva desconectada |
| Huawei SmartAX MT882 | 1 | Reserva fuera del montaje |
| PC-ADM / PC-SOP | 2 para pruebas | Dos equipos distintos confirmados; ADM vEthernet DHCP .20, SOP Wi-Fi DHCP .80; .60/.120 históricas; SOP temporal |
| Adaptador ASIX USB–Gigabit Ethernet | 1 observado | Ethernet de la PC usada para configuración y pruebas ADM |
| Host Hyper-V / PC-ADM | 1, mismo equipo | Windows Pro, 15,25 GB RAM, 12 lógicos; DHCP .20 en vEthernet (vSwitch-ADM); .11 reservado sin usar |
| VM SRV-01 | 1 instalada | Server2025 Standard Evaluation Desktop Experience inglés; generación2, 4 GB, 2 vCPU, disco60 GB en D:; AD/DNS y DHCP/relay verificados; SMB/GPO preparados; IIS Server/ADM probado |
| Móviles | 2 previstos | Validaciones de DHCP/SMB aún pendientes |

No publicar números de serie, MAC de clientes, nombres personales ni claves. Los roles PC-ADM/PC-SOP describen conexión e IP de la prueba, no una persona: la misma PC se utilizó sucesivamente para configurar ambos sectores.

## Materiales y cableado

El montaje histórico previo al agregado SOP usaba cuatro enlaces: PC-ADM–switch, AP-ADM–switch, switch–WAN R-01 y LAN R-01–LAN AP-SOP. La VM actual usa el host/PC-ADM y no agregó cable. Si se incorpora un host físico independiente, agrega un cable; si PC-SOP pasa a Ethernet, agrega otro. El objetivo completo anterior de tres PC cableadas exige revisar ese agregado, no declarar que la prueba Wi-Fi ya cumple todo el cableado académico.

Ver [tabla de puertos](01-armado-fisico.md). Cat 5e/6 terminado; longitudes y etiquetas físicas por relevar. Los números de puertos de switch indicados son una convención propuesta, no evidencia fotográfica completa.

Usar fuentes correspondientes y verificar etiqueta/polaridad/corriente. WA830RE: 9 V / 0,6 A; MW325R: 5 V / 0,6 A según etiqueta. No intercambiar por semejanza de conector. Switch y R-01 requieren sus fuentes propias. Sin rack/UPS/patch panel obligatorio para esta prueba.

Switch SOP no administrable incorporado según operador; modelo y validación de enlaces no confirmados. Conteo final de cables/PC por relevar en reunión. PC-SOP actual es temporal y no debe darse por cliente definitivo del TFI.

Discos observados30/11: padre SRV-01.vhdx Dynamic36MiB y diferencial AVHDX15,63GiB, nominal60GB. Exportación completa privada presente en D:\TFI-Respaldos\Exportacion-20261130\SRV-01 y GPO en D:\TFI-Respaldos\GPO; no sumar como hardware adicional. No inventariados aún clientes definitivos que llevará el equipo.

## Reunión y pruebas de clientes definitivos

Se incorporaron PCs compatibles que usaron adm01/adm02 y sop01/sop02; al menos clientes ADM y SOP cableados, otros mediante Wi-Fi. Hubo un cliente inicialmente Home que pasó a Pro según operador. Se usaron Android/iPhone para las pruebas móviles informadas. El número de PCs conectadas simultáneamente y modelos no se deducen del número de cuentas ni de leases históricas.

SW-SOP funcionó en el montaje según confirmaciones; no se recibió modelo/puertos finales. USB Ethernet adicional en cliente SOP observado (NX USB2.0 Fast Ethernet Adapter); no publicar MAC ni nombres de PC. Wireshark4.6.10 x64 y Npcap1.89 instalados en SRV-01 para análisis. Cadena activa consultada al cierre: AVHDX2.65GiB y VHDX16.16GiB, frente a cadena histórica distinta; no se documentó fusión manual. [Detalle y límites](../evidencias/2026-11-30-clientes-monitoreo-cierre.md).
