# Evidencia de routing entre hosts — 29/11/2026

Fuentes: texto de terminal y capturas aportados por el operador. Las capturas se realizaron con Pktmon nativo de Windows, sin Wireshark instalado. Se publican extractos técnicos revisados; se excluyen rutas de perfil, nombres personales, MAC de clientes, tráfico ajeno y archivos ETL completos sin revisar. No se presentan estos extractos como archivos de captura originales ni como una inspección remota del hardware.

## Condiciones e identidad de extremos

Dos PC distintas, identificadas por hostname e ipconfig en evidencia privada: PC-ADM Ethernet 192.168.50.60/26, gateway .1; PC-SOP Wi-Fi 192.168.50.120/26, gateway .65, SSID TFI-Soporte. ADM al switch ADM; SOP al Mercusys, este por LAN a LAN del WR850N. Wi-Fi doméstico de ADM desconectado durante la validación final. No puente Windows ni Internet Connection Sharing.

## Resultados

| ID | Prueba | Resultado y límite |
|---|---|---|
| E18 | Identidades e interfaces | Dos equipos distintos; .60 ADM cableada, .120 SOP inalámbrica |
| E19 | Reglas ICMP Windows | ADM y SOP con permiso entrante limitado al otro host; en SOP se comprobó Enabled True, Inbound, Allow y direcciones local .120/remota .60 |
| E20 | Ruta errónea de ADM | Find-NetRoute eligió WiFi .1.103, next hop .1.1; prueba contaminada por red doméstica, no aceptada |
| E21 | Ruta ADM corregida | Find-NetRoute eligió Ethernet .60, índice 20, next hop .50.1; ADM→SOP todavía fallaba con SPI activo |
| E22 | Capturas previas | ADM emitía solicitudes .60→.120 hacia MAC WAN de R-01; SOP no mostraba esas solicitudes. El control local falló cuando SOP perdió asociación Wi-Fi |
| E23 | Control SOP recuperado | Tras reinicio de PC-SOP y reconexión correcta, ping local a .65 volvió a 4/4 |
| E24 | Desactivar solo SPI IPv4 R-01 | Cambio autorizado, seguido de ADM→SOP 4/4; evidencia consistente con bloqueo de tráfico iniciado desde WAN por SPI. Sin apagar firewall Windows, DMZ ni port forwarding |
| E25 | ADM→SOP a las 15:45 | 4/4, TTL127, 34/46/56/60 ms; media 49 ms |
| E26 | SOP→ADM | Operador confirmó 4/4 |
| E27 | Captura en SOP, iniciador ADM | Solicitudes .60→.120 y respuestas .120→.60, id 1, secuencias 96–99; IP origen ADM conservada al llegar a SOP |
| E28 | Ping ADM de las 15:50 | 4/4, mínimo 36 ms, máximo 117 ms, media 60 ms |
| E29 | Captura en ADM, iniciador SOP | Solicitudes .120→.60 y respuestas .60→.120, id 1, secuencias 17–20; origen SOP conservado al llegar a ADM |
| E30 | Reinicio de R-01, intento inicial | ADM recibió Destination host unreachable desde .1; SOP estaba conectado al Wi-Fi doméstico, por lo que no cuenta como fallo de persistencia del router |
| E31 | Tras reinicio y SSID corregido | Operador confirmó 4 enviados/4 recibidos desde ADM y desde SOP. Resultado informado, no segunda captura Pktmon posterior al reinicio |

## Extractos revisados de captura

Captura en SOP, archivo privado identificado como TFI-sinNAT-20261129-155011; conversión con 1295 eventos y sin eventos perdidos. Para cada secuencia 96, 97, 98 y 99 aparecen ambos sentidos:

```text
192.168.50.60 > 192.168.50.120: ICMP echo request, id 1, seq 96, length 40
192.168.50.120 > 192.168.50.60: ICMP echo reply, id 1, seq 96, length 40
```

Captura en ADM, archivo privado identificado como TFI-sinNAT-ADM-20261129-155434; 8130 eventos convertidos y sin eventos perdidos. Solicitudes recibidas desde MAC WAN de R-01 y respuestas enviadas por Ethernet a R-01. Secuencias completas revisadas: 17, 18, 19 y 20:

```text
192.168.50.120 > 192.168.50.60: ICMP echo request, id 1, seq 17, length 40
192.168.50.60 > 192.168.50.120: ICMP echo reply, id 1, seq 17, length 40
```

Las múltiples líneas por secuencia son observaciones del mismo paquete en componentes de Windows; no se cuentan como pings adicionales. El TTL127 es compatible con un salto desde Windows, pero la preservación de origen se sostiene en las IP de la captura, no solo en TTL.

## Conclusión con alcance

Se comprobó forwarding ICMP bidireccional entre hosts de las dos /26 conservando el origen en los flujos capturados. Los pings se repitieron con éxito informado tras reiniciar R-01 y corregir el SSID de SOP. La condición de funcionamiento actual incluye NAT off, SPI IPv4 off y reglas ICMP de host limitadas. Esto no prueba todos los protocolos, la tabla interna del router, DHCP Relay, seguridad radio exacta ni servicios Windows.

G1 conserva pendiente su cierre formal por tabla efectiva y gateway WAN .10 provisional; ya no está pendiente la demostración básica de ICMP entre dos hosts sin NAT. G2 sigue pendiente por completo.
