# Evidencia revisada — Server, AD/DNS y DHCP — 29/11/2026

Resumen de capturas y texto de terminal aportados; no ejecución del agente en Server. Se omiten credenciales, identificadores de VM/clientes, perfiles personales y conversaciones. Para secuencia y recuperación ver [relevo](../sesiones/2026-11-29-server-ad-dhcp.md).

| ID | Comprobación | Resultado y alcance |
|---|---|---|
| S01 | Host Windows Pro/Hyper-V | 15,25 GB RAM visibles, 12 lógicos; D: 89 GB libres inicialmente; no VMware |
| S02 | Falta de memoria | 6 GB y luego 4 GB no arrancaban; RAM host libre 2,99 GB; liberar hasta 7,01 permitió arrancar con 4096 MB |
| S03 | VM y vSwitch | Settings muestra 4096 MB, 2 vCPU, Secure Boot, una NIC; External vSwitch-ADM sobre ASIX, host sharing activado |
| S04 | Host tras external switch | vEthernet (vSwitch-ADM) .60/26 gateway .1; Wi-Fi doméstico separado; no asignación .11 |
| S05 | Sistema instalado | Windows Server 2025 Standard Evaluation Desktop Experience, inglés; disco mostrado por Setup de 60,0 GB |
| S06 | NIC sin conexión/VLAN | Not connected corregido a vSwitch-ADM; se indicó quitar VLAN2 marcada; alcance posterior positivo |
| S07 | Server IPv4 y control local | .10/26 gateway .1; ping .2 4/4, 0–1 ms TTL64 |
| S08 | Regla ICMP Server | TFI-Ping-Clientes Enabled True, Inbound Allow ICMPv4 tipo8; local .10, remotos .60/.120 |
| S09 | SOP→Server | Operador informó 4/4; sin nueva captura sin NAT específica de este flujo |
| S10 | Nombre/DNS/zona | hostname SRV-01; DNS NIC .10; Argentina Standard Time UTC−03 tras corrección |
| S11 | Rol AD DS | Install-WindowsFeature Success True; no restart solicitado en instalación de rol |
| S12 | Promoción | Bosque tecno.test/TECNO, niveles2025, DNS/GC sí; controles previos aprobados, solo aviso delegación; reinicio e ingreso al dominio |
| S13 | Get-ADDomain | DNSRoot tecno.test, NetBIOSName TECNO |
| S14 | Servicios AD | NTDS, DNS y Netlogon Running |
| S15 | DNS local | A SRV-01 → .10; SRV LDAP → srv-01.tecno.test:389. Consulta local también devolvió AAAA link-local, sin prueba IPv6 entre LAN |
| S16 | DNS desde ADM | A y SRV respondidos por .10 con destino correcto |
| S17 | DNS desde SOP temporal | Mismos A y SRV correctos; consulta explícita a .10, no prueba de DHCP ni unión al dominio |
| S18 | Rol DHCP | Instalación Success True, post-install grupos/autorizar Done |
| S19 | Servicio/autorización | DHCPServer Running tras reiniciar servicio; Get-DhcpServerInDC .10 srv-01.tecno.test |
| S20 | Ámbitos | LAN-ADM .20–.49/26, LAN-SOP .80–.109/26; ambos Inactive; concesión 8h |
| S21 | Opciones por ámbito | 003 ADM .1/SOP .65, 006 .10, 015 tecno.test, 051 28800 |
| S22 | Activación/automático ADM | Instrucción entregada, **no ejecutada ni confirmada** al corte |

Extractos de resultados normalizados:

```text
DNSRoot: tecno.test     NetBIOSName: TECNO
Running: DNS, Netlogon, NTDS, DHCPServer
SRV-01.tecno.test A 192.168.50.10
_ldap._tcp.dc._msdcs.tecno.test SRV srv-01.tecno.test priority 0 weight 100 port 389
DHCP autorizado: 192.168.50.10 srv-01.tecno.test
LAN-ADM 192.168.50.0 255.255.255.192 Inactive 192.168.50.20 192.168.50.49 08:00:00
LAN-SOP 192.168.50.64 255.255.255.192 Inactive 192.168.50.80 192.168.50.109 08:00:00
```

Conclusión: sistema instalado, dominio promovido y DNS A/SRV respondiendo desde ambas LAN. DHCP preparado/autorizado pero ámbitos inactivos en último resultado; no hay lease ni relay verificado. No se aprueban G2, unión cliente, autenticación de usuarios del escenario, SMB, GPO ni IIS con estas salidas.
