# Relevo — SRV-01, AD/DNS y preparación DHCP — 29/11/2026

Estado posterior a [routing verificado](2026-11-29-routing-verificado.md). Fuentes: capturas y salidas de consola aportadas durante la sesión. Se publican hechos técnicos revisados, sin conversaciones, nombres personales, contraseñas, DSRM ni discos virtuales. La actualización documental no configura equipos.

## Anfitrión y almacenamiento

El hipervisor real es **Hyper-V en Windows Pro**, no VMware. El Windows anfitrión y el Server instalado están en inglés; usar los nombres de menús en inglés en las instrucciones. El host existente es también PC-ADM de prueba; no se agregó un equipo físico ni otro cable. Conserva .60/26 en vEthernet (vSwitch-ADM), gateway .1. HOST-01 .11 permanece como reserva del diseño, no IP asignada en esta sesión.

Inventario informado: 15 GB de RAM redondeados y 12 procesadores lógicos; consulta posterior mostró 15,25 GB visibles. Espacio libre inicial redondeado C: 41 GB, D: 89 GB, E: 7 GB; valores puntuales, no capacidad actual garantizada. Se eligió guardar la VM en D:. La última captura de Settings muestra base D:\TFI-Redes\SRV-01\SRV-01 en Smart Paging File Location. El disco virtual visible tenía nombre generado con SRV-01 y un identificador; no se afirma nombre exacto del VHDX final ni que todos los archivos ya hayan sido auditados.

Configuración visible: generación 2, Secure Boot enabled, 2 virtual processors, 4096 MB RAM y una NIC. Se indicó RAM fija sin Dynamic Memory, sin captura final de esa casilla. Disco del instalador: 60,0 GB sin asignar; creación dinámica prevista, tipo dinámico final pendiente de inspección. La recomendación anterior de 80 GB no corresponde al tamaño instalado.

## Incidencias de instalación

1. Se intentaron 6144 MB: Hyper-V no pudo reservar RAM, error 0x800705AA. Con 4096 MB también falló por memoria, 0x8007000E. El host tenía solo 2,99 GB libres; tras liberar aplicaciones mostró 7,01 GB libres y arrancó con 4096 MB. No volver a subir RAM sin revisar memoria disponible.
2. Se creó vSwitch-ADM **External** sobre ASIX USB to Gigabit Ethernet Family Adapter, con Allow management operating system to share this network adapter marcado y VLAN de gestión desmarcada. La IP .60 pasó a vEthernet (vSwitch-ADM); no duplicarla en NIC física.
3. El resumen UEFI indicaba fallo de arranque del DVD. Reiniciar y atender Press any key to boot from CD or DVD permitió iniciar el instalador; no se desactivó Secure Boot como solución. El aviso Mouse input not captured no impedía usar teclado.
4. La primera ISO era es-es. El operador eligió inglés, eliminó la primera VM y recreó SRV-01. No se verificó limpieza del VHDX anterior: comprobar archivos/espacio antes de borrar cualquier resto. No volver a instalar sobre el disco actual.
5. Se instaló **Windows Server 2025 Standard Evaluation (Desktop Experience)** en disco virtual de 60 GB. No Datacenter, no Server Core. Credencial local privada; sesión mejorada de Hyper-V con Clipboard habilitado. La contraseña de Administrator y la de DSRM se excluyen de Git aunque se hayan mencionado durante la conversación.
6. Se renombró Windows invitado a SRV-01 y se reinició. Se asignó IPv4 .10/26, gateway .1, DNS preferido .10 y alternativo vacío. No se desactivaron IPv6 ni firewall.
7. Tras recrear, la NIC estaba Not connected; se seleccionó vSwitch-ADM. Una captura mostró Enable virtual LAN identification con ID 2 marcado: se indicó desmarcarlo. Prueba posterior: SRV-01 .10/26 llegó a AP-ADM .2 con 4/4, 0–1 ms, TTL64. Mantener VLAN desactivada en VM y host.
8. En SRV-01 se creó TFI-Ping-Clientes: ICMPv4 tipo 8 entrante permitido solo desde .60 y .120 hacia .10, Profile Any; salida Enabled True y PrimaryStatus OK. Operador informó SOP→SRV-01 4/4. No apertura global de firewall.
9. Nombre SRV-01 y DNS .10 comprobados por consola. Zona inicial Pacific Standard Time; Set-TimeZone -Id "Argentina Standard Time" cambió UTC−08 a UTC−03 y la representación local de 16:21 a 21:21. No se aportó auditoría NTP ni se probó aún sincronización de clientes.

## AD DS y DNS completados

Install-WindowsFeature AD-Domain-Services -IncludeManagementTools: Success True, Restart Needed No. Promoción GUI: Add a new forest, dominio tecno.test, NetBIOS TECNO, niveles bosque/dominio Windows Server 2025, DNS y Global Catalog activos, RODC no seleccionado. DSRM privado. No crear delegación DNS para este bosque aislado; advertencia de zona padre ausente esperada y único aviso visible. Rutas C:\Windows\NTDS para base/logs y C:\Windows\SYSVOL. C: es disco del invitado cuyo archivo reside en D: del host.

Prerequisites Check completó todos los controles; se instaló, reinició y accedió con cuenta administrativa del dominio. No repetir la promoción ni crear otro bosque. Comprobaciones posteriores: Get-ADDomain devuelve tecno.test/TECNO, NTDS/DNS/Netlogon Running; registro A SRV-01.tecno.test → .10 y SRV _ldap._tcp.dc._msdcs.tecno.test → srv-01.tecno.test puerto389.

Consultas A y SRV **dirigidas explícitamente a -Server .10** exitosas desde PC-ADM y PC-SOP con IP manual. No prueban todavía selección automática de DNS, unión al dominio de un cliente, Kerberos/SMB ni DHCP. PC-SOP actual es temporal y no será necesariamente la definitiva; no fue unida al dominio y no requiere unión para estas pruebas.

## DHCP instalado, autorizado y configurado sin activar

Install-WindowsFeature DHCP -IncludeManagementTools: Success True, sin reinicio. Post-install wizard: Creating security groups Done y Authorizing DHCP server Done. Se reinició solo DHCPServer; advertencias Waiting for service seguidas de Running. Get-DhcpServerInDC: .10 / srv-01.tecno.test.

| Ámbito | Red | Pool | Máscara | Gateway (003) | DNS (006) | Sufijo (015) | Estado observado |
|---|---|---|---|---|---|---|---|
| LAN-ADM | 192.168.50.0 | .20–.49 | 255.255.255.192 | .1 | .10 | tecno.test | Inactive |
| LAN-SOP | 192.168.50.64 | .80–.109 | 255.255.255.192 | .65 | .10 | tecno.test | Inactive |

Ambas concesiones 08:00:00, opción51 28800 segundos. Creación mediante Add-DhcpServerv4Scope -State InActive y opciones por Set-DhcpServerv4OptionValue; resultados leídos con Get-DhcpServerv4Scope y Get-DhcpServerv4OptionValue. No volver a crear ámbitos que ya existen.

## Punto exacto de pausa y retorno

**Último estado confirmado: ambos ámbitos Inactive.** Se dieron instrucciones de activarlos y pasar la PC-ADM física a automático; el operador las dejó para después. No se aportó ejecución ni resultado. No hay concesiones verificadas, captura DHCP, relay configurado ni G2 aprobado.

Al retomar consultar Get-DhcpServerv4Scope. Si siguen inactivos, activar ambos, comprobar Active y probar ADM en **vEthernet (vSwitch-ADM)**. Cambiar IP y DNS del cliente a automático, renovar solo esa interfaz y obtener su ipconfig /all. Esperado .20–.49/26, gateway .1, DNS/DHCP Server .10 y sufijo tecno.test. Confirmar concesión en servidor. SRV-01 conserva .10 fijo, y SOP .120 manual hasta relay. No tocar Default Switch/WSL ni la NIC del servidor para renovar cliente.

Cuando ADM cambie IP, las reglas ICMP limitadas a .60 ya no cubrirán ese origen: revisar LocalAddress/RemoteAddress en PC-ADM, PC-SOP y TFI-Ping-Clientes del Server. Adaptar a concesión/reserva real antes de interpretar un ping fallido; no ampliar automáticamente a todo Any. DNS y otros roles usan reglas propias, no la regla ICMP.

Después configurar relay solo en LAN .65 de R-01 hacia .10, sin activar DHCP local de router/AP; probar concesión SOP .80–.109, gateway .65 y DNS/DHCP Server .10. Capturar DORA/giaddr antes de cerrar G2. No unir a dominio la PC-SOP temporal como requisito de esta prueba.

G1 conserva cierre formal pendiente por tabla efectiva/gateway WAN .10; continuar servicios no resuelve ese pendiente. DNS A/SRV ya probado desde ambas LAN. OU/cuentas/grupos, permisos SMB, GPO, IIS/intranet, PTR/zona inversa, clientes definitivos, móviles, monitoreo, .pkt e informe final pendientes. Respaldos actuales del Server y R-01 tras SPI off no confirmados. Evaluación/activación y actualizaciones pendientes de revisar; no inventar Internet operativo.

## Ampliación de Soporte, aún no montada

Se consultó agregar un switch no administrable: viable desde un LAN amarillo WR850N a un único uplink del switch SOP, clientes/Mercusys por LAN a ese switch, sin cambiar subred/gateway. WAN Mercusys vacía; nunca unir switch SOP a switch ADM. Modelo, incorporación física y pruebas no confirmados; no contarlo como equipo/cable en uso.

## Continuación30/11 que sustituye el punto de pausa

Los ámbitos se activaron y se validaron leases en ambos sectores, relay/DORA y persistencia. También se configuraron cuentas, shares, GPO e IIS; se guardó exportación VM. Ver [relevo vigente](2026-11-30-preparacion-equipo.md). Mantener este registro como historia, no ejecutar de nuevo creación/promoción.
