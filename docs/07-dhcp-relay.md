# 07 DHCP central y relay

> Estado vigente30/11: ámbitos **Active**, leases ADM .20/SOP .80 verificados en Server y clientes. Relay R-01 a .10, DORA/giaddr .65 capturado, renovación tras ciclo WR850N confirmada. G2 probado después con clientes y móviles; incidente Declined recuperado y seguimiento pendiente (ver actualización final). Procedimiento de creación/activación siguiente es referencia histórica, no repetir si ya existe.

## Alcance

SRV-01 tiene una sola NIC en Administración y entrega direcciones a ambas LAN. Administración llega directamente por broadcast; Soporte requiere relay en R-01. Los broadcasts no cruzan routers por una ruta estática.

## Ámbitos y opciones

| Campo | ADM | SOP |
|---|---|---|
| Nombre | LAN-ADM | LAN-SOP |
| Scope ID | 192.168.50.0 | 192.168.50.64 |
| Rango | .20 a .49 | .80 a .109 |
| Máscara | 255.255.255.192 | 255.255.255.192 |
| Opción 003 Router | 192.168.50.1 | 192.168.50.65 |
| Opción 006 DNS | 192.168.50.10 | 192.168.50.10 |
| Opción 015 Sufijo | tecno.test | tecno.test |
| Concesión inicial | 8 horas | 8 horas |

Servidores, gateways y AP tienen IP fija fuera de los pools. .60 y .120 son IP de diagnóstico fuera de los rangos. No habilitar DHCP en routers o AP ni crear un ámbito para la red histórica de tránsito.

## Servidor

1. Instalar rol DHCP, completar configuración posterior y autorizar SRV-01 en AD.
2. Crear ambos ámbitos con tabla anterior. Configurar opciones por ámbito, especialmente el gateway diferente; no copiar .1 a Soporte.
3. Crear primero inactivos, aplicar opciones y revisar conflictos antes de activar ámbitos. Si se automatiza, ejecutar solo sobre ámbitos nuevos y verificar si ya existen.

```powershell
Install-WindowsFeature DHCP -IncludeManagementTools
Add-DhcpServerInDC -DnsName 'SRV-01.tecno.test' -IPAddress 192.168.50.10
Add-DhcpServerv4Scope -Name 'LAN-ADM' -StartRange 192.168.50.20 -EndRange 192.168.50.49 -SubnetMask 255.255.255.192 -LeaseDuration 0.08:00:00 -State InActive
Add-DhcpServerv4Scope -Name 'LAN-SOP' -StartRange 192.168.50.80 -EndRange 192.168.50.109 -SubnetMask 255.255.255.192 -LeaseDuration 0.08:00:00 -State InActive
Set-DhcpServerv4OptionValue -ScopeId 192.168.50.0 -Router 192.168.50.1 -DnsServer 192.168.50.10 -DnsDomain 'tecno.test'
Set-DhcpServerv4OptionValue -ScopeId 192.168.50.64 -Router 192.168.50.65 -DnsServer 192.168.50.10 -DnsDomain 'tecno.test'
```

## Procedimiento de activación inicial, ya realizado

No repetir Add-DhcpServerv4Scope: ambos ámbitos ya existen. El asistente post-install creó grupos y autorizó srv-01.tecno.test .10; Restart-Service DHCPServer aplicado y Get-Service devolvió Running. Las opciones003/006/015 y 8 horas se comprobaron con Get-DhcpServerv4OptionValue. Ver [evidencia S18–S22](../evidencias/2026-11-29-server-ad-dhcp.md).

**Ya realizado después del relevo29/11; conservar como referencia de reconstrucción.** En SRV-01, consultar estado y activar si siguen inactivos:

```powershell
Get-DhcpServerv4Scope
Set-DhcpServerv4Scope -ScopeId 192.168.50.0 -State Active
Set-DhcpServerv4Scope -ScopeId 192.168.50.64 -State Active
Get-DhcpServerv4Scope
```

En la PC-ADM **física**, ncpa.cpl → vEthernet (vSwitch-ADM) → Properties → IPv4: Obtain an IP address automatically y Obtain DNS server address automatically. No cambiar la NIC de SRV-01 ni Default Switch/WSL.

```powershell
ipconfig /renew "vEthernet (vSwitch-ADM)"
ipconfig /all
```

Revisar solo la interfaz del laboratorio: IP .20–.49/26, gateway .1, DNS .10, DHCP Server .10 y sufijo tecno.test. En SRV-01 comprobar lease de ADM:

```powershell
Get-DhcpServerv4Lease -ScopeId 192.168.50.0
```

No publicar MAC/hostnames personales. Si no obtiene lease, registrar estado/errores y comprobar ámbito activo, autorización, binding y enlace. No encender DHCP local del router/AP. Si hay que recuperar gestión antes de corregirlo, .60/26 gateway .1 y DNS .10 son la configuración manual previa, siempre verificando que la IP siga libre.

Cambiar de .60 a una concesión deja sin coincidencia las reglas ICMP limitadas a .60: revisar y ajustar en ADM (LocalAddress), SOP y SRV-01 (RemoteAddress). No interpretar por sí solo ese ping fallido como fallo de DHCP. El Server sigue fijo .10; SOP pasó después de .120 manual a DHCP .80 al probar relay.

## Relay en R-01

1. Confirmar que el firmware ofrece DHCP relay, no simplemente DNS relay o WAN DHCP Client.
2. Seleccionar como lado de clientes la LAN .65 y como servidor destino 192.168.50.10. Guardar sin encender un DHCP local paralelo.
3. Verificar que las reglas permitan relay hacia .10 y las respuestas por R-01 entre ambas LAN. Revisar UDP 67 del relay/servidor y UDP 67/68 del lado de clientes según implementación.
4. Inspeccionar en la captura el `giaddr` o comportamiento equivalente del relay: debe identificar la subred Soporte, normalmente .65. Si identifica otra subred y el servidor no selecciona el ámbito correcto, registrar el fallo. No agregar un pool ajeno para ocultarlo.

Si no existe relay o no funciona, **G2 está bloqueado por capacidad**. Dos ámbitos creados en Server no solucionan ese bloqueo. No agregar RRAS al controlador, otra NIC o DHCP local como cambio silencioso de arquitectura.

## Comprobar G2

1. En PC-ADM y PC-SOP cambiar IPv4 y DNS a automático; ejecutar release/renew desde consola local, no en la NIC estática del servidor.
2. Verificar rango, máscara, gateway, DNS y DHCP Server .10 con ipconfig /all.
3. Asociar los dos móviles y comprobar concesiones de ambas LAN en SRV-01. Registrar MAC privada usada sin publicar identificadores innecesarios.
4. Capturar Discover/Offer/Request/ACK y el relay desde Soporte. Si ya tiene concesión, un renew puede no mostrar el intercambio inicial completo; documentar el caso.

**G2 aprobado:** clientes de ambas LAN reciben automáticamente opciones de su ámbito desde .10, sin DHCP alternativo, y mantienen acceso DNS/servicios.

## Evidencia de funcionamiento y persistencia

WR850N LAN Settings IPv4: DHCP Enable despliega selector; seleccionar **DHCP Relay**, Remote Server Address **192.168.50.10**, Save y reabrir para comprobar. Enable se refiere a la función seleccionada, no habilitar servidor local por defecto. AP sin DHCP. NAT off permanece.

Clientes renovados: ADM .20/26 gateway .1, SOP .80/26 gateway .65; DNS/DHCP Server .10, sufijo tecno.test, 8h. Leases Active en scopes respectivos. En Server captura Pktmon512 bytes, verbose3/hex identifica Discover/Offer/Request/ACK, xid0xE00B9F04, giaddr .65, yiaddr .80, opciones correctas. Origen relay observado .1:67→.10:67 y retorno .10:67→.65:67; giaddr identifica SOP aunque IP externa sea WAN .1. [Extracto revisado](../evidencias/2026-11-30-servicios-y-respaldo.md).

Después de desconectar/reconectar alimentación de WR850N sin Reset y renovar Wi-Fi SOP, operador confirmó todos los campos válidos. La dirección debe caer entre .80 y .109, no aparecer ambas direcciones. No reservas ni captura posterior al reinicio verificadas. Móviles y clientes definitivos pendientes; no afirmar G2 integrado completo solo por dos PC. Las reglas ICMP antiguas .60/.120 requieren adaptación a leases reales.

## Incidente de agotamiento y recuperación, posterior a pruebas de clientes

Clientes definitivos y móviles ya funcionaron según [C01–C12](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). No obstante, LAN-SOP llegó a100%: seis concesiones Active y24 Declined/BAD_ADDRESS, no treinta usuarios. Cliente .81 había detectado duplicado (evento4199) y usado APIPA. MAC conflictiva coincidió con USB Ethernet de otra PC que mostraba .84 automática. No se atribuye causa final a IP manual, VMware ni switch.

En SRV-01 se indicaron exportación con Leases y retirada temporal del enlace sospechoso; se aplicó limpieza específica y la salida posterior confirmó24libres/6ocupadas/20%. Estos comandos modifican estado y no son rutina automática:

```powershell
Export-DhcpServer -File "C:\TFI\Evidencias\DHCP-antes-limpieza-$(Get-Date -Format yyyyMMdd-HHmmss).xml" -Leases
Remove-DhcpServerv4Lease -ScopeId 192.168.50.64 -BadLeases
```

**No omitir -BadLeases:** con solo ScopeId se borrarían todas las concesiones del ámbito. No limpiar sin guardar evidencia/aislar causa si está activa. Consulta de seguimiento en Server, no en cliente sin módulo DHCP:

```powershell
Get-DhcpServerv4Lease -ScopeId 192.168.50.64 -BadLeases
Get-DhcpServerv4ScopeStatistics -ScopeId 192.168.50.64 | Format-List Free,InUse,PercentageInUse
```

Cliente USB retornó .84 Preferido con DHCP/DNS .10, gateway .65 y Wi-Fi desconectado; operador confirmó todo bien. Esto es recuperación breve, no causa raíz demostrada ni garantía tras todos los reinicios. No ampliar el pool para esconder Declined.
