# 01 Armado físico actual

> **Actualización de cierre30/11:** ver [estado vigente](estado.md) y [C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Las secciones de preparación anteriores a la actualización final de esta guía son históricas; no repetir creación de servicios.

Prueba controlada, sin Internet. Configurar AP aislados antes de unirlos. Los resultados siguen en [estado](estado.md).

| Cable de prueba | Conexión | Observación |
|---|---|---|
| P01 | PC-ADM Ethernet → SW-ADM puerto 1 | Host vEthernet, DHCP .20/26 observado |
| P02 | AP-ADM Ethernet → SW-ADM puerto 2 | WA830RE .2/26 |
| P03 | SW-ADM puerto 3 → WAN R-01 | WAN .1/26; no LAN amarillo |
| P04 | LAN 2 R-01 → LAN 1 AP-SOP | Mercusys .66/26; LAN 1 de R-01 también puede usarse si libre |

PC-SOP → Wi-Fi TFI-Soporte → AP-SOP. Son cuatro cables para esta variante; relevar números finales y longitudes, no confundir esta numeración con la histórica. HOST-01 futuro va al switch ADM; un cliente SOP cableado va a un LAN libre del WR850N.

**Prohibido unir el switch ADM a un LAN amarillo de R-01:** puentearía los sectores. WAN Mercusys vacía; Zyxel, Belkin y Huawei desconectados. No hay enlace WAN-WAN. Ver [esquema](diagramas/topologia-r01.svg).

Durante gestión se mantuvo Wi-Fi doméstico para chatear y Ethernet manual sin gateway/DNS. Para pruebas entre LAN, desconectar redes ajenas y VPN en ambos hosts y documentar interfaces. No crear Internet Connection Sharing ni puentes Windows. La red doméstica y Zyxel coincidieron en 192.168.1.0/24 durante preparación; eso requirió Wi-Fi temporalmente apagado para identificar el equipo correcto.

## Hyper-V y ampliación futura

La VM SRV-01 corre ahora en la PC-ADM, compartiendo su cable ASIX mediante vSwitch-ADM externo. No se agregó HOST-01 físico ni cable de Server; .11 sigue reservado. La IP host está en vEthernet (ahora DHCP .20, antes manual .60), la VM .10 tiene su propia NIC virtual sin VLAN.

Se consultó switch no administrable para SOP: un solo LAN R-01 a un puerto del nuevo switch, clientes y LAN Mercusys al switch; no conectar a SW-ADM ni hacer doble uplink. Es ampliación posible sin cambiar direcciones, todavía no confirmada. Mantener cuatro cables como conteo actual.

## Actualización: switch SOP agregado

El operador informó conexión de otro switch no administrable, sin modelo/puertos ni resultado final de enlace. WAN WR850N sigue hacia switch ADM; LAN amarillo WR850N hacia switch SOP, un único uplink. Clientes SOP al nuevo switch; Mercusys por LAN puede quedar directo a WR850N o pasar al switch. No enlace switch ADM–SOP. Los cuatro cables de la tabla son históricos; la base esperada con el nuevo uplink es cinco, más cables de clientes adicionales, con conteo actual pendiente. [Guía de compañeros](guia-companeros-ias.md).

## Resultado de pruebas con el montaje ampliado

Las afirmaciones previas de cuatro cables/current y de ampliación no confirmada quedaron superadas. SW-SOP se usó con clientes; funcionamiento informado y diagrama actualizado, modelo y puertos pendientes. El bypass temporal fue de SW-ADM (ASIX directo a WAN), no prueba aislada de SW-SOP. Después se restituyó ASIX→SW-ADM→WAN y la intranet siguió funcionando. No culpar a un switch solo por no ser administrable.

Antes de desmontar se indicó fotografiar montaje/puertos y rotular R-01, AP-ADM, AP-SOP y SW-SOP; no se aportó aún el inventario final de etiquetas/puertos. R-01 tiene dos IP, .1/26 ADM y .65/26 SOP; AP .2/.66 son gestión, no gateways de clientes. SW-SOP no necesita IP.
