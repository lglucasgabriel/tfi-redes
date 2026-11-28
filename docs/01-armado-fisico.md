# 01 Armado físico

## Antes de conectar

Revisar preparación, inventario y tabla IP. Configurar IP/DHCP de los AP aislados antes de unirlos a las LAN, para no introducir servidores DHCP ajenos. Dejar el tránsito C05 desconectado hasta preparar los dos routers.

## Administración

1. Colocar SW-ADM, R-ADM y HOST-01 en la mesa del sector, con ventilación y fuentes identificadas.
2. Conectar PC-ADM a puerto 1 del switch con C01.
3. Conectar HOST-01 a puerto 2 con C02.
4. Una vez configurado AP-ADM, conectar su Ethernet al puerto 3 con C03.
5. Conectar LAN 1 de R-ADM al puerto 4 con C04. No usar su WAN para este cable.

## Soporte

6. Conectar PC-SOP a LAN 1 de R-SOP con C06.
7. Una vez configurado AP-SOP, conectar LAN 1 del Zyxel a LAN 2 de R-SOP con C07.
8. Dejar WAN y DSL del Zyxel vacíos. Su función es AP, no módem ni router entre redes.

## Tránsito

9. Tras asignar .129/30 y .130/30 a las WAN y preparar rutas/reglas, unir WAN de R-ADM a WAN de R-SOP con C05.
10. Verificar indicadores de enlace y negociación. Si no hay enlace, comprobar cable/Auto MDI-X; no cambiar rutas para corregir una falla física.
11. No agregar cable entre LAN de los routers, switches o AP de distintos sectores. Eso uniría los bridges y anularía la separación física prevista.
12. Etiquetar los dos extremos de cada cable y fotografiar el montaje sin claves visibles.

## Plano esquemático

```text
PC-ADM ── SW-ADM ── LAN R-ADM WAN ── WAN R-SOP LAN1 ── PC-SOP
            │                                      LAN2 ── LAN AP-SOP
            ├── HOST-01 → VM SRV-01                            ⋮ Wi-Fi
            └── AP-ADM → Wi-Fi → móvil ADM                  móvil SOP
```

El plano no fija medidas arquitectónicas ni longitudes. Confirmar siete cables reales y anotar los puertos si la serigrafía difiere. Sin Internet en esta fase; no conectar al proveedor.
