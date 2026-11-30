# 06 Dominio y DNS

## Estado comprobado

SRV-01 ya es controlador del bosque **tecno.test**, NetBIOS **TECNO**, niveles bosque/dominio Windows Server 2025; DNS y Global Catalog activos, no RODC. NTDS/DNS/Netlogon Running. Promoción y reinicio completados; no volver a crear el bosque. Las contraseñas administrativas/DSRM son privadas y no forman parte del repo.

Consultas A SRV-01 → .10 y SRV LDAP → srv-01.tecno.test:389 exitosas en Server y desde ambas LAN con -Server .10 explícito. No prueban aún DNS por DHCP ni unión de clientes. Intranet y zona inversa/PTR siguen pendientes, no ejecutar esas pruebas como si ya existieran. Ver [evidencia S11–S17](../evidencias/2026-11-29-server-ad-dhcp.md).

## Crear el bosque (referencia para reconstrucción)

1. Verificar G1, nombre SRV-01, IPv4 .10/26, gateway .1 y hora correcta.
2. En Administrador del servidor, Agregar roles y características, instalar Servicios de dominio de Active Directory y herramientas de administración.
3. Seleccionar Promover este servidor a controlador de dominio y Agregar un nuevo bosque.
4. Usar dominio `tecno.test`, NetBIOS `TECNO`, DNS instalado y catálogo global. Mantener opciones compatibles con la versión elegida; no seleccionar niveles funcionales incompatibles con futuros controladores.
5. Introducir contraseña DSRM privada y guardarla fuera del repo. Revisar advertencias del asistente; la falta de delegación de una zona padre en este bosque de laboratorio puede ser esperable, pero no ignorar errores de prerrequisitos.
6. Completar promoción y reiniciar. Acceder con administración del dominio para tareas administrativas, no con las cuentas comunes del proyecto.

Ejemplo equivalente para un equipo nuevo, no para volver a crear un dominio existente:

```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
Install-ADDSForest -DomainName 'tecno.test' -DomainNetbiosName 'TECNO' -InstallDNS
```

El comando solicita la contraseña de recuperación y puede reiniciar. Revisar contexto antes de ejecutar.

## Configurar y comprobar DNS

1. Comprobar zona directa tecno.test y registros del controlador, incluidos SRV de localización.
2. Confirmar registro A SRV-01 → .10. Crear A `intranet` → .10.
3. Crear zona inversa para 192.168.50 y PTR de .10. Una zona inversa organizada /24 no cambia las máscaras /26 de las interfaces.
4. No configurar reenviadores públicos para simular Internet inexistente. Los clientes deben consultar .10 para los nombres del dominio.
5. Probar desde ambas LAN con IP manual antes de depender de DHCP:

```powershell
nslookup SRV-01.tecno.test 192.168.50.10
nslookup intranet.tecno.test 192.168.50.10
nslookup -type=SRV _ldap._tcp.dc._msdcs.tecno.test 192.168.50.10
```

## Red y firewall

Permitir únicamente desde las redes de laboratorio los servicios de dominio requeridos. DNS utiliza TCP/UDP 53; además AD puede requerir Kerberos 88, LDAP 389, SMB 445, RPC 135 y puertos RPC dinámicos TCP, sincronización UDP 123 y cambio de contraseña 464, entre otros según operación. No reducir AD a abrir solamente DNS y SMB. Consultar fuentes oficiales y reglas del rol instalado.

No habilitar toda la tabla de servicios de Windows sin criterio ni exponerla a redes externas. Comprobar perfiles de firewall, resolución, localización del DC y reloj antes de atribuir cualquier fallo al dominio. Capturar evidencias de zona, consultas y errores relevantes sin contraseñas.

## Comandos de validación ya usados

```powershell
Get-ADDomain | Select-Object DNSRoot,NetBIOSName
Get-Service NTDS,DNS,Netlogon
Resolve-DnsName SRV-01.tecno.test -Type A -Server 192.168.50.10
Resolve-DnsName _ldap._tcp.dc._msdcs.tecno.test -Type SRV -Server 192.168.50.10
```

Las dos últimas consultas también se ejecutaron desde PC-ADM y PC-SOP temporal. Esta última no se unió al dominio; su reemplazo definitivo debe repetir pruebas. La zona horaria Argentina Standard Time está aplicada; no hay aún evidencia de sincronización NTP ni autenticación Kerberos desde cliente. La AAAA link-local observada localmente no demuestra routing IPv6; no se desactivó IPv6 para instalar AD.

## Avance posterior30/11

OU/cuentas/grupos creados; política efectiva y dcdiag parcial verificados, ver [sesión](../sesiones/2026-11-30-preparacion-equipo.md). A intranet→.10 creado, HTTP por nombre Server/ADM funciona. Inversa AD integrada50.168.192.in-addr.arpa con actualizaciones seguras y PTR10→SRV-01.tecno.test; Resolve-DnsName .10 -Type PTR -Server .10 devolvió Answer. La zona /24 no cambia interfaces /26. Estas comprobaciones sustituyen pendientes iniciales de intranet/PTR; sincronización horaria cliente y unión definitiva siguen pendientes.
