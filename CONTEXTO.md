# Contexto operativo vigente — pruebas y cierre del 30/11/2026

Leer [estado](docs/estado.md), [último relevo](sesiones/2026-11-30-clientes-monitoreo-cierre.md) y [C01–C20](evidencias/2026-11-30-clientes-monitoreo-cierre.md). Ya no rige como próximo paso «esperar a compañeros»: los clientes reales y móviles se probaron.

WR850N WAN .1/26 ADM y LAN .65/26 SOP, dos switches (SW-SOP no administrable, modelo/puertos pendientes), AP-ADM WA830RE .2 y AP-SOP MW325R .66 LAN-LAN, WAN Mercusys vacía. Dos /26, sin Internet/VLAN/NAT, SPI IPv4 off autorizado en laboratorio, Windows Firewall on. G1 formal tabla efectiva/gateway WAN .10 provisional aún pendiente; Server no enruta.

Host PC-ADM Hyper-V, ASIX a SW-ADM, vSwitch-ADM externo con sharing, VM SRV-01 .10/26 fija, DNS .10/gateway .1, 4GB/2vCPU/60GB nominal. ASIX host reiniciado recuperó ARP externo de VM; guest restart no alcanzó. Test TCP80 SOP→Server True y montaje con switch reincorporado confirmado. NIC Untagged. Host .20 DHCP observado; .11 reservado, no usado.

AD/DNS/PTR y DHCP/relay existentes. Clientes unidos, objetos a TFI2026/Equipos, login adm01/adm02/sop01/sop02, mapeos A/Z y S/Z y permisos positivos/negativos confirmados. Reselección de GG_Administracion/GG_Soporte mediante selector de grupos corrigió mapeos; sin causa XML comprobada. Bloqueo300s informado, HTML gpresult generado pero no inspeccionado completo. sop03 creada no login individual informado. Android/iPhone en ambos sectores probaron intranet/carpetas según operador; capturas individuales por reunir.

Incidente: SOP .81 Duplicado/APIPA, eventos4199 identificaron MAC coincidente con USB de otra PC SOP, cuya .84 era DHCP. Ámbito se agotó6 Active+24 Declined (.86–.109). Remove-DhcpServerv4Lease -ScopeId .64 -BadLeases tras indicar exportación previa/retirada USB liberó24; NO borrar Active. Reincorporación USB .84, Wi-Fi off y ausencia de nuevos problemas informada, no causalidad definitiva. VMware instalado y ms_bridge ausente no prueban causa. Conservar una interfaz y consultar BadLeases si reaparece; no ampliar pool ni desactivar DAD por intuición.

Perfmon CPU/memoria/red y captura HTTP adjuntos revisados. Pktmon HTTP-SMB-20261130-141940,512bytes,todos componentes,6913 paquetes; No events lost del logger y Packet drop count569 de conversión son métricas distintas. Wireshark4.6.10/Npcap1.89 instalado; GET/200 .81↔.10 TCP80, SMB2 TCP445 ReadRequest/Response sobre archivos. Write seleccionado srvsvc no prueba escritura de archivo. Capturas SMB con nombres/pcap/gpresult crudos privados. CSV10/10 HTTP200,6–134ms,media27.3,mediana8.5: muestra14:58:44–14:59:02, no uptime continuo.

NTDS/DNS/Netlogon/DHCPServer/W3SVC Running observados. Sistema mostró agotamiento DHCP corregido, DNS externo compatible sin Internet, KDC7 y LsaSrv6038/NTLM por analizar. No declarar salud perfecta por servicios activos.

Nuevo respaldo GPO4 y DHCP XML sin error en C:\TFI\Respaldos\Cierre-20261130-150055. Cadena activa18.81GiB (padre16.16+diferencial2.65), D:42.48GiB libre antes. Exportación a D:\TFI-Respaldos\Exportacion-Cierre-20261130-1500 indicada y operador informó guardada; no listado final ni restauración. Exportación nocturna anterior conserva evidencia de carpetas. No borrar AVHDX ni importar DC duplicado. Claves en archivo privado fuera checkout por elección expresa; no publicar valores.

Pendientes: .pkt y PDF no recibidos; fotos/puertos/modelo SW-SOP, gpresult completo usuario/equipo, anexos móviles/clientes y verificación final de respaldos. Reboot adicional router y bloqueo IP temporal solo guiados, no ejecutados. Operador ensaya con host+cliente SOP; no asegurar desmontaje definitivo. En casa puede abrir C:\Datos dentro VM aunque acceso UNC externo requiera adaptar enlace. No recrear infraestructura.
