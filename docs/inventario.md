# Inventario y materiales

| Equipo | Cantidad | Rol elegido |
|---|---|---|
| TP-Link TL-WR850N | 1 | R-ADM, router Administración y extremo de tránsito |
| Mercusys MW325R | 1 | R-SOP, router Soporte y extremo de tránsito |
| TP-Link TL-SF1008D | 1 | Switch Administración, 8 puertos 10/100 |
| TP-Link TL-WA830RE | 1 | AP-ADM, punto de acceso Administración |
| Zyxel VMG5940-T20K | 1 | AP-SOP, punto de acceso Soporte |
| Belkin F7D5301 v1 | 1 | Reserva desconectada |
| Huawei SmartAX MT882 | 1 | Reserva fuera del diseño |
| PC cableadas | 3 previstas | Cliente Administración, cliente Soporte y anfitrión Server |
| Teléfonos | 2 previstos | Uno por AP para las validaciones |

Los dispositivos de red fueron informados como disponibles. Confirmar modelos de las PC, edición Windows, teléfonos, fuentes y revisiones antes de ejecutar. Los roles elegidos no demuestran que el firmware ya pase las pruebas.

## Cableado

Siete cables en uso: cuatro enlaces al switch, dos enlaces en Soporte y uno de tránsito. Cat 5e o Cat 6 UTP terminado RJ45 macho a macho. Seis tramos directos para LAN; el tránsito puede utilizar directo si alguno de sus puertos admite Auto MDI/MDIX. Si no hay enlace y ambos extremos carecen de esa función, comprobar necesidad de un cable cruzado.

El switch TL-SF1008D tiene Auto MDI/MDIX según ficha oficial. Esto no prueba la función en los dos puertos WAN del tránsito. Medir cada recorrido y registrar metros reales: no reutilizar una estimación vieja como relevamiento.

| Cable | Recorrido | Metros reales |
|---|---|---|
| C01 | PC-ADM a SW-ADM puerto 1 | Por medir |
| C02 | HOST-01 a SW-ADM puerto 2 | Por medir |
| C03 | AP-ADM Ethernet a SW-ADM puerto 3 | Por medir |
| C04 | R-ADM LAN 1 a SW-ADM puerto 4 | Por medir |
| C05 | R-ADM WAN a R-SOP WAN | Por medir |
| C06 | PC-SOP a R-SOP LAN 1 | Por medir |
| C07 | AP-SOP LAN 1 a R-SOP LAN 2 | Por medir |

Usar esta tabla como lista de compra y relevar cada longitud antes de adquirir tramos. Se puede llevar un octavo cable como repuesto opcional.

## Alimentación

Individualizar fuente del TL-SF1008D, del WR850N, del MW325R, del WA830RE y del Zyxel. Confirmar tensión, polaridad y corriente compatible con cada etiqueta. Agregar alimentación/cargador de cada PC y tomas suficientes. No intercambiar fuentes por semejanza del conector. No se requieren rack, UPS, patch panel ni crimpadora al usar cables terminados.

Si una PC no tiene RJ45, requiere un adaptador USB-Ethernet compatible. No se supone que ya exista ni que haga falta una segunda interfaz en HOST-01: este diseño usa routers físicos y Server con una sola NIC de datos.
