# Dispositivos disponibles

Inventario informado por el usuario. No implica funcionamiento comprobado ni acceso administrativo disponible.

| Equipo | Cantidad | Capacidad o papel a evaluar |
|---|---|---|
| Mercusys MW325R | 1 | Router Wi-Fi; candidato a routing o AP. Confirmar versión, NAT y relay |
| TP-Link TL-WR850N | 1 | Router Wi-Fi; candidato a routing o AP. Confirmar revisión y firmware |
| Zyxel VMG5940-T20K | 1 | Equipo de proveedor; comprobar permisos y funciones antes de asignar rol |
| TP-Link TL-SF1008D | 1 | Switch común 8 puertos 10/100; no usar como switch VLAN administrable |
| Huawei SmartAX MT882 | 1 | Equipo ADSL antiguo; no asumir utilidad como router Ethernet entre áreas |
| Belkin F7D5301 v1 | 1 | Candidato a AP de respaldo; verificar estado y configuración |
| TP-Link TL-WA830RE | 1 | Extensor con modo AP documentado en varias revisiones; confirmar versión |
| Cables UTP | Cantidad/longitudes sin relevar | Disponibles según usuario; priorizar Cat 5e o Cat 6 terminados |
| PC físicas | Conexión confirmada, modelos sin registrar | Identificar PC Administración, Soporte y anfitrión de Server |
| Windows Server | Un compañero dispone de él; detalles desconocidos | Debe ejecutarse virtualizado según consigna |

## Alimentación y accesorios

Individualizar fuente del switch y fuente de cada router/AP utilizado. Registrar tensión, corriente, polaridad y compatibilidad; no intercambiarlas por apariencia del conector. Confirmar cargadores de las PC y tomas suficientes. No se incluyen rack ni UPS como compra para rendir.

No se confirmó que haya adaptadores USB a Ethernet. Si hacen falta, registrar uno por PC que carezca de RJ45. La cantidad final de interfaces y cables depende de la arquitectura de dos redes.

## Relevamiento pendiente por equipo

Completar modelo, revisión de hardware, firmware, IP actual, acceso al panel, puertos Ethernet disponibles, modos AP/router, rutas estáticas, opción de NAT, reglas de firewall y relay DHCP. Guardar capturas sin contraseñas. No instalar firmware ni resetear equipos para llenar esta tabla.

## Cables de la variante anterior

Se habían propuesto cinco enlaces al switch: PC Administración, PC Soporte, anfitrión, LAN del MW325R y Ethernet del WA830RE. **No es el cableado definitivo de dos redes**. Si todos esos puertos forman un mismo bridge, no existe aislamiento de capa 2 entre áreas.
