# Incorporar equipos a Administración y Soporte

Guía vigente tras las pruebas del 29/11/2026. La conectividad ICMP entre dos hosts está comprobada; AD y DNS A/SRV de SRV-01 ya probados; DHCP instalado/autorizado con ámbitos Inactive y servicios de aplicación pendientes. Un equipo nuevo no necesita actuar como router, relay ni hacer NAT.

## Conexión física o Wi-Fi

| Sector | Cable | Wi-Fi | Gateway del cliente |
|---|---|---|---|
| Administración | Puerto libre de SW-ADM TL-SF1008D | TFI-Administracion, WA830RE | 192.168.50.1 |
| Soporte | LAN amarillo libre del WR850N o LAN libre del Mercusys | TFI-Soporte, MW325R | 192.168.50.65 |

El switch ADM llega a **WAN** WR850N. El Mercusys llega por **LAN a LAN** WR850N; su WAN permanece vacía. No conectar el switch ADM a un LAN amarillo del WR850N: uniría los segmentos. PC-ADM de prueba sigue por cable, no necesita Wi-Fi ADM. No crear puentes Windows, compartir Internet ni enchufar un router doméstico adicional con DHCP activo.

## Hoy: IPv4 manual hasta comprobar la activación y concesiones DHCP

| Campo | Administración | Soporte |
|---|---|---|
| Subred | 192.168.50.0/26 | 192.168.50.64/26 |
| Máscara | 255.255.255.192 (prefijo 26) | 255.255.255.192 (prefijo 26) |
| IP de los equipos de prueba actuales | .60 | .120 |
| Gateway | 192.168.50.1 | 192.168.50.65 |
| DNS del diseño | 192.168.50.10; DNS A/SRV comprobado | 192.168.50.10; DNS A/SRV comprobado |

**No copiar .60 o .120 en varios equipos:** ya están ocupadas por las PC de prueba. Antes de asignar otra IP registrar una dirección única y comprobar inventario/equipo; que un ping no responda no demuestra que esté libre. Reservadas: .1/.65 router, .2/.66 AP, .10 Server y .11 host previsto. No usar .0/.63/.64/.127 (red/broadcast). Mantener IP manual fuera de pools futuros .20–.49 y .80–.109. Como ejemplos sujetos a revisión de disponibilidad: .59 ADM y .119 SOP; no se asignaron ni probaron durante la sesión.

Sin DHCP local, dejar automático ahora puede producir 169.254.x.x. DNS .10 ya resuelve SRV-01 y registros de AD desde ambas LAN; eso no equivale a tener DHCP funcionando. Consultar DNS con -Server .10 sirve para diagnóstico, pero también se debe comprobar el DNS configurado por el cliente. El laboratorio no ofrece Internet: el aviso «sin Internet» es esperado.

## Redes simultáneas y diagnóstico nativo Windows

Durante pruebas, desconectar Wi-Fi doméstico, VPN y otras redes ajenas en ambos equipos. En SOP confirmar TFI-Soporte, no el SSID doméstico. No modificar adaptadores Hyper-V/WSL para solucionar un ping. Se puede restaurar la conexión doméstica después de medir.

```powershell
ipconfig
netsh wlan show interfaces
Find-NetRoute -RemoteIPAddress 192.168.50.120
```

El último comando es para ADM: debe elegir vEthernet (vSwitch-ADM) .60 vía .1 en la prueba actual. En SOP consultar destino .60: debe elegir Wi-Fi .120 vía .65. Para un equipo nuevo adaptar IP destino/origen. ping -S fija el origen, pero también hay que verificar la ruta seleccionada; no sustituye desconectar redes ajenas.

Prueba entre las dos PC actuales:

```powershell
# Ejecutar en PC-ADM
ping -n 4 -S 192.168.50.60 192.168.50.120
# Ejecutar en PC-SOP
ping -n 4 -S 192.168.50.120 192.168.50.60
```

Son respuestas válidas las de la IP destino; «Destination host unreachable» desde el gateway es fallo aunque el resumen diga 4 recibidos. Si SOP da «Error general», comprobar asociación e IPv4 antes de capturar o cambiar el router. La placa Wi-Fi de la PC-SOP perdió asociación en esta sesión; reiniciarla y reconectar resolvió el síntoma observado.

## Firewall de cada Windows

Mantener firewall habilitado. La regla de las PC de prueba permite **solo ping entrante del otro equipo**, no SMB, DNS, AD ni equipos nuevos. PowerShell **como administrador**, ejecutar solo si no existe la regla:

```powershell
# Solo en PC-ADM .60
New-NetFirewallRule -Name "TFI-Ping-Soporte" -DisplayName "TFI Ping desde Soporte" -Direction Inbound -Action Allow -Protocol ICMPv4 -IcmpType 8 -LocalAddress 192.168.50.60 -RemoteAddress 192.168.50.120 -Profile Any
# Solo en PC-SOP .120
New-NetFirewallRule -Name "TFI-Ping-Administracion" -DisplayName "TFI Ping desde Administracion" -Direction Inbound -Action Allow -Protocol ICMPv4 -IcmpType 8 -LocalAddress 192.168.50.120 -RemoteAddress 192.168.50.60 -Profile Any
```

En un equipo nuevo crear, si hace falta para la prueba, una regla equivalente con **su propia LocalAddress y el interlocutor real como RemoteAddress**, y nombre identificable. Cambiar IP puede dejar la regla antigua sin efecto. Una regla limitada a .60 no autoriza ping desde todo Administración. Evitar duplicados; inspeccionar con Get-NetFirewallRule y Get-NetFirewallAddressFilter. Al retirar el laboratorio, eliminar únicamente las reglas TFI que corresponda retirar, no restablecer todo el firewall.

```powershell
# Ejemplo de inspección en PC-SOP
Get-NetFirewallRule -Name "TFI-Ping-Administracion" | Format-List Name,Enabled,Direction,Action
Get-NetFirewallRule -Name "TFI-Ping-Administracion" | Get-NetFirewallAddressFilter | Format-List LocalAddress,RemoteAddress
```

R-01 funciona actualmente con **SPI IPv4 off**: al estar ADM en WAN, SPI activo bloqueaba el inicio ADM→SOP en las pruebas controladas. Es una concesión del montaje aislado. No conectar esa WAN a Internet conservando esta configuración ni desactivar otros firewalls por extensión. Registrar y revisar cualquier cambio posterior.

## Capturar sin instalar herramientas

En el receptor, PowerShell elevado, iniciar captura breve y luego generar cuatro pings desde el otro equipo:

```powershell
$tfiCaptura = "$env:TEMP\TFI-validacion-$(Get-Date -Format yyyyMMdd-HHmmss)"
pktmon status
pktmon filter list
pktmon start --capture --pkt-size 128 --file-name "$tfiCaptura.etl"
```

Si ya hay captura en curso, identificarla antes de interrumpirla; revisar filtros antes de interpretar ausencia de tráfico. Finalizar en el receptor tras los pings:

```powershell
pktmon stop
pktmon etl2txt "$tfiCaptura.etl" --out "$tfiCaptura.txt"
Select-String -Path "$tfiCaptura.txt" -Pattern '192\.168\.50\.60.*192\.168\.50\.120|192\.168\.50\.120.*192\.168\.50\.60'
```

Adaptar patrón para equipos nuevos. La captura es local al receptor, no al router. Verificar solicitudes y respuestas conservando origen real; duplicados de Pktmon por componentes no son paquetes adicionales. Mantener archivos íntegros privados y publicar solo extractos revisados.

## Después de instalar y validar DHCP/AD

Una vez aprobado G2, pasar clientes y móviles a IPv4/DNS automático: ADM debe recibir .20–.49, gateway .1; SOP .80–.109, gateway .65; ambos DNS y DHCP Server .10, máscara /26, sufijo tecno.test. Server, host y AP mantienen sus IP fijas. No cambiar clientes a automático antes de que el servicio funcione ni activar DHCP del Mercusys/WA830RE para compensarlo.

Para dominio usar edición Windows compatible (Pro/Education/Enterprise), DNS interno .10, hora correcta y credenciales autorizadas; seguir [clientes y móviles](09-clientes-moviles.md). Aplicar reglas de los servicios necesarios por rol, sin abrir todo el firewall. ICMP exitoso no demuestra autenticación, permisos ni DHCP Relay.

Antes de dar de alta un dispositivo registrar etiqueta genérica, sector, interfaz/SSID/puerto, IP o concesión, máscara, gateway, DNS, ruta y resultados. No publicar claves ni identificadores personales. Una reserva DHCP o dirección nueva debe incorporarse al inventario para evitar duplicados.

## Particularidades vigentes del host Hyper-V y próximos clientes

La PC-ADM física aloja ahora SRV-01. Su IP .60 está en **vEthernet (vSwitch-ADM)**; si se prueba DHCP se cambia/renueva solo esa interfaz. El host no pasó a .11. Server conserva .10 fijo y no se pone en automático. No usar Default Switch ni WSL para el Server; VM con una NIC a vSwitch-ADM, VLAN desmarcada.

Al obtener ADM una IP de .20–.49, actualizar reglas ICMP referidas a .60: regla local de ADM, remoto permitido en SOP y remoto permitido en TFI-Ping-Clientes de SRV-01. Mantener permisos limitados a interlocutores realmente usados o reservas documentadas; no abrir Any para compensar una concesión nueva. El DHCP del router/AP sigue apagado. La activación DHCP y el lease ADM siguen pendientes al corte; no asumir que ya ocurrió por estar escrito el procedimiento.

PC-SOP de pruebas actual no será necesariamente la definitiva. Para probar ping, DNS o DHCP no necesita unión al dominio ni instalar herramientas adicionales. Un cliente definitivo debe repetir obtención de IP, A/SRV, hora y acceso antes de unión; después probar permisos/GPO con cuentas del escenario. Las cuentas/OU aún no se crearon.

Ampliación opcional: un switch no administrable SOP puede conectarse con un solo uplink a LAN amarillo WR850N, y clientes/Mercusys a sus puertos LAN. No cambia subred/gateway; WAN Mercusys vacía, nunca unir switch SOP a ADM. No montado ni probado todavía.
