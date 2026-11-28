# 13 Packet Tracer

## Objetivo

Representar las dos LAN, el tránsito /30, dos AP y los servicios simulables. El archivo anterior de tres VLAN no es un entregable de esta topología y no se incorpora como actual.

## Construcción

1. Crear archivo nuevo TecnoSoporte-dos-LAN-transito.pkt.
2. Agregar dos routers con dos interfaces Ethernet enrutables cada uno, un switch en Administración, dos AP, dos PC, un servidor y dos teléfonos.
3. Router Administración: interfaz LAN .1/26 y tránsito .129/30. Router Soporte: LAN .65/26 y tránsito .130/30. Habilitar interfaces; revisar cableado y módulos si están caídas.
4. Administración: PC, Server-PT .10/26 y AP .2/26 en el switch, gateway .1 y DNS .10 donde aplique.
5. Soporte: PC y AP .66/26 en el mismo segmento LAN .65. Si el modelo simulado no tiene switch interno, agregar un switch en la simulación y anotar que representa los puertos LAN del equipo físico, no un segundo switch comprado.
6. Configurar SSID, WPA2 y teléfonos. No etiquetar sectores como VLAN.
7. Agregar rutas de retorno y relay en el router de Soporte. No configurar NAT entre sectores.
8. Crear ámbitos según la etapa 07, DNS de intranet y HTTP. Eliminar o corregir pools predeterminados incompatibles.
9. Probar ping entre hosts, DHCP, DNS y HTTP por nombre desde ambos sectores. Guardar archivo y configuraciones.

## Ejemplo Cisco IOS para la simulación

Los nombres de interfaces son ejemplos: cotejar el modelo antes de pegar. En R-ADM:

```text
interface FastEthernet0/0
 ip address 192.168.50.1 255.255.255.192
 no shutdown
interface FastEthernet0/1
 ip address 192.168.50.129 255.255.255.252
 no shutdown
ip route 192.168.50.64 255.255.255.192 192.168.50.130
```

En R-SOP:

```text
interface FastEthernet0/0
 ip address 192.168.50.65 255.255.255.192
 ip helper-address 192.168.50.10
 no shutdown
interface FastEthernet0/1
 ip address 192.168.50.130 255.255.255.252
 no shutdown
ip route 192.168.50.0 255.255.255.192 192.168.50.129
```

Guardar con copy running-config startup-config y revisar después de reiniciar si se prueba persistencia. Estos comandos pertenecen a routers Cisco simulados, **no al panel del Mercusys o TP-Link**.

## Límites

Router-PT con interfaces independientes no prueba capacidades del firmware doméstico. Server-PT no demuestra AD DS, NTFS, GPO ni SMB móvil real. Documentar esas funciones con Windows Server. Antes de subir un .pkt, revisar claves del laboratorio incluidas en su configuración; no publicar secretos reales.
