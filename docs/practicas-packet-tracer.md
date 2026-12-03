# Packet Tracer desde cero y prácticas de defensa

## Topología
Usar [imagen final](diagramas/topologia-final.png). Un2911 R-01; dos2960 SW-ADM/SW-SOP; dosAccessPoint-PT; unServer-PT; dosPC ADM cableadas; unaPC SOP cableada; unaLaptop SOP Wi-Fi y dosSmartphone-PT.
Cable directo: G0/0→SW-ADM; G0/1→SW-SOP; SW-ADM→Server,dosPC,AP; SW-SOP→PC,AP. Total8cables. Server representa host+VM por el mismo cable. Etiquetar equivalencias reales; no inventar VLAN ni tercer switch.

## Router: configuración CLI
Si aparece diálogo inicial responder no. Desde Router>:
~~~text
enable
configure terminal
hostname R-01
interface GigabitEthernet0/0
 description Administracion - WAN del WR850N
 ip address 192.168.50.1 255.255.255.192
 no shutdown
 exit
interface GigabitEthernet0/1
 description Soporte - LAN del WR850N
 ip address 192.168.50.65 255.255.255.192
 ip helper-address 192.168.50.10
 no shutdown
 exit
end
copy running-config startup-config
~~~
Enter confirma destino. Sin NAT ni ruta por defecto a .10. Interfaces conectadas no requieren rutas estáticas.
Modos: >usuario; enable→#; configure terminal→(config)#; interface→(config-if)#; exit sube nivel; end vuelve a#. En# ya no necesita enable. Espacio avanza --More--.

## Server-PT
Desktop→IP Configuration→Static: .10/26,GW.1,DNS.10 (todas192.168.50.x).
Services→DHCP→On. Add nuevo/Save seleccionado:
| Pool | Inicio | Máscara | Gateway | DNS | Max users |
|---|---|---|---|---|---|
| LAN-ADM o serverPool | .20 | 255.255.255.192 | .1 | .10 | 30 |
| LAN-SOP | .80 | 255.255.255.192 | .65 | .10 | 30 |
No dejar pool por defecto incompatible.
DNS→On: registros A intranet.tecno.test y srv-01.tecno.test→192.168.50.10. HTTP→On, editar index.html y Save.

## Wi-Fi
AP→Config→Port1→On: SSID TFI-Administracion/canal1 oTFI-Soporte/canal11, WPA2-PSK/AES y clave privada. Port0 cable.
Laptop sin radio: Physical→apagar→módulo Wi-Fi compatible→encender. PC Wireless oWireless0→asociar SSID/seguridad. Smartphone→Wireless0. DHCP en clientes.
AP-PT genérico puede no permitir IP gestión: .2/.66 en nota representa físico, no ajuste efectivamente implementado.
ADM debe recibir .20–49/26,GW.1,DNS.10; SOP .80–109/26,GW.65,DNS.10.

## Verificaciones
PC→Desktop→Command Prompt:
~~~text
ipconfig /all
ping 192.168.50.10
ping 192.168.50.65
ping 192.168.50.82
arp -a
~~~
Cambiar .82 por concesión actual de cliente SOP. Primer ping puede esperar ARP: repetir. Ping a interfaz router no demuestra llegada a cliente remoto.
Web Browser→http://intranet.tecno.test desde ambos sectores.
Router:
~~~text
show ip interface brief
show ip route
show running-config
~~~
Desde#; G0/0.1yG0/1.65up/up; rutasC .0/26y.64/26;L sonIP locales/32; no default route coherente sinInternet.
Switch→enable→show mac address-table. Generar tráfico antes si vacía. Aprende MAC origen por puerto; no asigna DHCP. Puertos PT no certifican bocas físicas.
cls/clear pueden no estar implementados en terminal PC simulada.

## Simulation: la prueba clave
1. Cerrar dispositivo→Simulation abajo derecha.
2. Edit Filters→Show All/None→ARP eICMP.
3. Add Simple PDU (sobre cerrado)→PC ADM→PC SOP.
4. Capture/Forward; abrir sobre en router.
5. OSI Model eInbound/Outbound: IP origen/destino se conserva sinNAT; MAC cambia al reenviar; TTL baja uno.
6. SolicitudICMP8; respuesta0, IP invertidas. TTL inicial de respuesta no tiene por qué coincidir con solicitud.
7. arp -a ADM muestra MAC de gateway para destino remoto, no MAC de PC SOP.
8. Volver Realtime; Esc/Select sale de lápiz/sobre.

## Ensayo reversible
Guardar primero. EnPC SOP anotar parámetros y pasar temporalmente aStatic con misma IP/máscara/DNS y gateway vacío. Probar host local vsserver remoto; restaurar DHCP y verificar. No guardar falla como versión final.

## Alcance
Cisco representa TP-Link/Mercusys, no sus menús/firmware. Server-PT simula DHCP/DNS/HTTP, no AD/GPO/NTFS/SMB Windows. No usar PT para certificar rendimiento físico. El modelo fue ajustado y practicado según conversación; esta actualización no vuelve a ejecutar un .pkt. [Materiales externos](servidor-compartido.md).
