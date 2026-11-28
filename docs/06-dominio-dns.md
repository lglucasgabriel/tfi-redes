# 06 Dominio y DNS

## Crear el bosque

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
