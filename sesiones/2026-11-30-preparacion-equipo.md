# Relevo — DHCP/relay, usuarios, SMB, GPO, IIS y respaldos — 30/11/2026

Continuación del [Server inicial](2026-11-29-server-ad-dhcp.md). Fuentes: terminal, capturas y confirmaciones aportadas por el operador. Los registros anteriores conservan el estado de su fecha; los ámbitos ya no están Inactive. No se ejecutaron cambios remotos por esta actualización documental. Claves confirmadas reunidas en archivo privado fuera del checkout por elección explícita del operador; el repositorio público contiene solo instrucciones de acceso.

## DHCP y relay comprobados

1. Set-DhcpServerv4Scope activó .0 y .64. Get-DhcpServerv4Scope mostró LAN-ADM .20–.49 y LAN-SOP .80–.109, /26, Active, 8 horas.
2. PC-ADM física cambió IPv4 y DNS a automático en vEthernet (vSwitch-ADM). Recibió .20/26, gateway .1, DHCP Server y DNS .10, sufijo tecno.test. Get-DhcpServerv4Lease de .0 registró .20 Active. La conexión Wi-Fi doméstica seguía separada en .1.x; no usarla para validar recorridos inter-LAN.
3. En WR850N LAN Settings IPv4 .65/26, DHCP Enable desplegó el modo Relay y Remote Server Address. Se seleccionó DHCP Relay destino .10 y se guardó; operador confirmó. Esta casilla habilita la función seleccionada, no necesariamente servidor DHCP local: no dejar modo Server. DHCP de los AP sigue OFF.
4. PC-SOP temporal cambió IP/DNS a automático en Wi-Fi TFI-Soporte. ipconfig /all mostró .80/26, gateway .65, DHCP Server/DNS .10, sufijo tecno.test y lease8h. En Server .80 apareció Active en scope .64. DNS A de SRV-01 desde SOP devolvió .10.
5. Pktmon nativo en Server, 512 bytes por paquete, sin filtros: archivo TFI-DHCP-20261130-004134, conversión682 eventos sin pérdidas. Se realizó release/renew en SOP durante la captura. Resúmenes mostraron .1:67→.10:67 y .10:67→.65:67; verbose3/hex permitió identificar DORA completo con xid 0xE00B9F04, giaddr .65 y yiaddr .80. Tipos DHCP opción53: 1/2/3/5. Oferta/ACK incluyen máscara /26, router .65, DNS .10, sufijo tecno.test, lease28800 segundos. Los duplicados por componentes Pktmon no son intercambios adicionales. El origen IP externo .1 identifica salida WAN del relay; giaddr .65 identifica la subred del cliente.
6. Se apagó/encendió alimentación de solo WR850N, sin Reset. Tras arrancar se renovó DHCP en SOP y el operador confirmó todos los campos esperados; no tiene que aparecer .109: es fin de pool, no segunda IP del cliente. Persistencia del relay verificada funcionalmente por confirmación; sin segunda captura DORA posterior al reinicio.

G2 tiene prueba funcional para **dos PC** y relay capturado/persistente. Cierre integrado con móviles/clientes definitivos y evidencias de entrega sigue pendiente. G1 conserva tabla efectiva y gateway WAN .10 provisional abiertos. IP actuales observadas ADM .20 / SOP .80; .60/.120 son históricas de diagnóstico, no actuales. No se confirmaron reservas DHCP. Reglas ICMP aún limitadas a IP anteriores deben revisarse antes de interpretar pings nuevos.

## AD: estructura y membresías

TFI2026 contiene OU Usuarios, Grupos, Equipos; se indicó y confirmó Protect container from accidental deletion en las cuatro. SRV-01 no se movió de Domain Controllers. Grupos GG_Administracion y GG_Soporte creados según procedimiento Global/Security. Get-ADGroupMember confirmó adm01/adm02 en Administración y sop01/sop02/sop03 en Soporte.

Usuarios en OU Usuarios, UPN @tecno.test, nombres de pantalla Administracion 01/02 y Soporte 01/02/03, Initials vacío. Primer intento colocó adm01 en Initials: se corrigió antes de terminar. Se indicó mantener Domain Users, no agregar privilegios administrativos, cambio obligatorio de contraseña al primer inicio. El operador confirmó una contraseña temporal común para estudiantes; valor guardado solo en archivo privado. No se aportó consulta individual de PasswordLastSet para cada usuario. Intento de buscar adm01 en Select Groups no lo encontraba; solución: Properties del usuario → Member Of → Add GG_Administracion, no buscar usuario en selector de grupos.

PC-SOP temporal ya puede apagarse: los clientes definitivos del equipo harán unión y pruebas. No se unió esa PC temporal al dominio. No dar por existentes objetos de clientes ni por comprobado inicio de sesión de adm01/sop01.

## SMB y NTFS preparados, acceso real de estudiantes pendiente

Carpetas reales **C:\Datos\Administracion**, **C:\Datos\Soporte**, **C:\Datos\Comun**; sustituye las rutas propuestas C:\TFI para archivos compartidos. IIS y respaldos sí usan C:\TFI. En cada carpeta se desactivó herencia, convirtiendo permisos a explícitos; se quitaron dos Users y CREATOR OWNER, conservando Administrators y SYSTEM. No volver a pulsar Enable inheritance. Sin Deny.

icacls verificó Administrators/SYSTEM Full (OI)(CI), grupo de sector Modify (OI)(CI), ambos grupos Modify para Comun. New-SmbShare creó nombres Administracion/Soporte/Comun sobre esas carpetas; Get-SmbShareAccess confirmó Administrators Allow Full y sector(es) Allow Change, sin Everyone. Estas salidas prueban configuración, no acceso efectivo desde cuentas comunes. Pendientes crear/modificar/borrar y rechazar sector ajeno desde clientes/móviles, sin sesión administrativa ni credenciales SMB reutilizadas.

## GPO configuradas

- TFI-Equipos vinculada a OU Equipos, Link Enabled Yes y GPO Enabled en captura. Interactive logon: Machine inactivity limit =300s, configurado según operador. SRV-01 queda fuera de esa OU. No hay prueba de bloqueo real del cliente aún.
- TFI-Usuarios vinculada a OU Usuarios. User Configuration → Preferences → Windows Settings → Drive Maps. Z: Update \\SRV-01\Comun, Reconnect, etiquetaComun. A: Update \\SRV-01\Administracion, filtro Security Group TECNO\GG_Administracion, User in group, Primary group sin marcar. S: Update \\SRV-01\Soporte, filtro GG_Soporte indicado y confirmado por procedimiento. Lista final muestra A/S/Z y rutas. Connect as vacío; sin credenciales embebidas. No se verificó todavía comportamiento al cambiar membresía ni eliminación de mapeos viejos; no afirmar que están configuradas esas opciones.
- Default Domain Policy: historial5, mínimo12, complejidadTrue, bloqueo5, duración15min, ventana15min. gpupdate /force completó Computer y User Policy; Get-ADDefaultDomainPasswordPolicy confirmó los seis valores. Máximo42 días/mínimo1 día se dejaron como estaban en pantalla. Allow Administrator account lockout quedó Enabled accidentalmente; se indicó volver a Not Defined, pero la consulta de los seis valores no verifica esa propiedad por separado. Reconfirmar si es necesario.

Las GPO de cliente están preparadas, **no verificadas con gpresult en cliente**. Protector de pantalla de usuario no se configuró como política adicional; el bloqueo elegido es Machine inactivity limit. El cambio inicial de contraseña debe realizarse desde Windows antes de usar SMB móvil; no usar DSRM para login normal.

## IIS e inversa DNS

Web-Server instalado según confirmación. Default Web Site detenido para liberar binding; TFI-Intranet creado, carpeta C:\TFI\Intranet, Application Pool TFI-Intranet propuesto por asistente (sin consulta posterior de identidad), HTTP All Unassigned:80 sin host header para aceptar IP/nombre. index.html mínimo escrito por PowerShell, contenido TecnoSoporte/sectores/recursos, sin secretos ni autenticación. Se conserva copia del HTML realmente usado en recursos/intranet/index.html; ejemplo anterior queda histórico.

localhost mostró página en captura. A intranet en zona tecno.test apunta .10; Create PTR no seleccionado al crearlo. Operador confirmó http://intranet.tecno.test en Server y PC-ADM física. Falta HTTP desde SOP/móviles, prueba por IP desde cliente y registro/captura HTTP. No se creó regla firewall80 manual en esta secuencia ni se verificó el alcance de las reglas automáticas IIS: no afirmar filtrado ya ajustado. HTTP solo demostrativo sin claves.

Zona inversa AD integrada IPv4 **50.168.192.in-addr.arpa**, red192.168.50, replicación al dominio y actualizaciones seguras indicadas por procedimiento y confirmación. No cambia máscaras /26. PTR 10→SRV-01.tecno.test creado y Resolve-DnsName .10 -Type PTR -Server .10 devolvió respuesta correcta. El PTR canónico es SRV-01, no intranet.

## Salud del DC y respaldos

dcdiag /test:Advertising /test:Services /test:SysVolCheck /test:NetLogons pasó Connectivity inicial y las cuatro pruebas. No es dcdiag completo ni prueba de todos los servicios/clientes. No se comprobó aún sincronización horaria de clientes.

Backup-GPO -All -Path C:\TFI\Respaldos\GPO produjo cuatro objetos sin error. Se seleccionó por error GpoDisplayName y mostró nombres vacíos; la propiedad correcta es DisplayName, la salida vacía no demuestra fallo del backup. Se copió carpeta GPO completa al host D:\TFI-Respaldos\GPO, confirmado por operador; contenido/restauración no probado. No se respalda dominio entero con Backup-GPO.

Consulta host: D:61,3GB libres antes de exportar. VM usa disco diferencial SRV-01_<identificador>.avhdx de16781410304bytes (15,63GiB) dependiente de SRV-01.vhdx dinámico de37748736bytes (36MiB), ParentPath vacío en padre; cadena activa aproximada15,66GiB. No contar solo AVHDX ni borrarlo. No se inspeccionó tipo/lista completa de checkpoints ni se fusionaron.

Se apagó Windows Server normalmente y se indicó esperar State Off antes de Export-VM. Export-VM -Name SRV-01 -Path D:\TFI-Respaldos\Exportacion-20261130 volvió sin errores; listado posterior confirma carpetas Snapshots, Virtual Hard Disks y Virtual Machines. Se guarda copia completa de exportación Hyper-V en el mismo D:, no respaldo probado por importación ni copia en otra unidad. Espacio remanente después no medido. No publicar/exportar la VM a Git ni importar un duplicado del DC en la misma red.

## Apagado autorizado y retorno con el equipo

Operador consultó apagar/desconectar todo para descansar: se indicó shutdown de invitado si estaba encendido, esperar Off, apagar host y desenchufar red, etiquetando cables. No hay confirmación posterior de desconexión física ni de reinicio tras exportación. Última comprobación del Server antecede a ese apagado/exportación.

Al retomar: reconectar según guía, red primero, host después y finalmente SRV-01; clientes después de que DNS/DHCP estén disponibles. No recrear bosque/cuentas/shares/GPO. Abrir [guía del equipo](../docs/retomar-con-equipo.md): validar servicios después del apagado, ediciones Windows, DHCP, unión a dominio, OU Equipos, cambio de contraseña y matriz de permisos/GPO. Pueden tomar otras IP del pool, no asumir .20/.80 como estáticas. Completar móviles, seguridad AP, pendientes WAN, monitoreo, .pkt y entrega.
