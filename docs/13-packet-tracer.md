# Packet Tracer: guía actual

**[Construcción, configuración y prácticas](practicas-packet-tracer.md)** e [imagen final](diagramas/topologia-final.png). El modelo se ajustó y practicó después del registro histórico. SW-SOP es switch externo TL-SF1005D real, no switch interno delWR850N ni tercer equipo. [Drive](servidor-compartido.md) enlaza materiales del autor sin inventario remoto comprobado. No se añadió binario .pkt aGit aquí.

## Preparación histórica (sustituida por guía actual)

# 13 Packet Tracer — representación de R-01

El archivo final no fue suministrado ni validado para esta variante. Crear/actualizar una simulación con un router, dos segmentos /26, dos AP, un switch externo ADM y otro switch externo SOP ya incorporado, más servicios simulables. Diagrama actual en [SVG](diagramas/topologia-r01.svg).

El 2911 tiene interfaces enrutadas, no el switch LAN integrado del WR850N. Se permite un switch genérico dibujado en SOP etiquetado **Switch interno del WR850N (representación, no equipo adicional)**: conectar PC y AP SOP allí y una sola interfaz del 2911 a ese símbolo. No usar dos interfaces enrutadas como puertos LAN del mismo bridge.

Ejemplo IOS, interfaces a cotejar con el modelo:

```text
interface GigabitEthernet0/0
 description Administracion - representa WAN de R-01
 ip address 192.168.50.1 255.255.255.192
 no shutdown
interface GigabitEthernet0/1
 description Soporte - representa LAN de R-01
 ip address 192.168.50.65 255.255.255.192
 ip helper-address 192.168.50.10
 no shutdown
```

No hay rutas estáticas entre redes directamente conectadas ni NAT. El helper es objetivo de simulación, no configuración ya validada en equipo físico. No simular gateway .10 como router: documentar discrepancia provisional del firmware real. Guardar startup-config si corresponde; revisar secretos antes de subir .pkt.

Server-PT puede representar DHCP/DNS/HTTP; no demuestra AD/GPO/NTFS/SMB móvil. Simulación Cisco no prueba compatibilidad TP-Link/Mercusys. Archivo antiguo y PNG WAN-WAN son históricos, no entregables finales actuales.

Actualización de montaje: usar el switch externo SOP para representar SW-SOP real; un símbolo adicional de switch interno del WR850N solo si resulta necesario y queda explícitamente etiquetado. No contar el símbolo interno como tercer switch físico. .pkt sigue pendiente; no se generó renombrando un diagrama ni una configuración IOS.
