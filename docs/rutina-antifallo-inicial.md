# Rutina antifallo inicial — antes de la defensa

Fecha: 30/11/2026. Guía de arranque, chequeo y recuperación para este montaje. **No garantiza que la falla no reaparezca:** se recuperó el enlace externo de SRV-01 tras reiniciar el ASIX del host, pero no se confirmó la causa definitiva. No ejecutar reinicios ni cambios si las comprobaciones ya funcionan.

## Identificar dónde ejecutar cada paso

| Equipo | Qué significa |
|---|---|
| **HOST** | PC física que ejecuta Hyper-V; fuera de la ventana Virtual Machine Connection. Su Ethernet físico es ASIX USB to Gigabit Ethernet Family Adapter |
| **SRV-01** | Windows Server dentro de la VM; su Ethernet es Microsoft Hyper-V Network Adapter |
| **CLIENTE** | PC unida al dominio, conectada al sector que se está probando, con su cuenta común |

En PowerShell del equipo que corresponda, `hostname` permite comprobar su identidad. Reiniciar el Ethernet de SRV-01 **no** reinicia el ASIX físico. Los cambios de HOST y Server requieren administrador; las pruebas de mapeo deben realizarse en la sesión normal del usuario, sin elevar.

## 1. Revisar cables y alimentación

```text
ASIX del HOST ── SW-ADM ── WAN del 850N (192.168.50.1/26)
                  └────── WA830RE AP-ADM (192.168.50.2/26)

LAN del 850N (192.168.50.65/26) ── SW-SOP ── clientes Soporte
LAN del Mercusys AP-SOP (.66/26) ── sector Soporte
```

- Un solo uplink de SW-SOP al LAN del 850N; no conectar SW-SOP directamente a SW-ADM ni hacer doble enlace.
- WAN de Mercusys vacía. Su LAN puede ir a SW-SOP o directamente al LAN del 850N.
- ASIX siempre en Administración: mover su cable a Soporte también cambia el enlace de la VM, cuya IP sigue siendo .10 de Administración.
- Host conectado a corriente, sin suspensión durante la demostración. Usar puertos USB/cables firmes y evitar desconectar/reconectar durante pruebas.
- Clientes de prueba con una sola interfaz de laboratorio: cable **o** Wi-Fi. No cambiar adaptadores VMware/WSL por estar presentes.
- No conectar otro servidor DHCP al laboratorio ni resetear equipos.

## 2. Encender en orden

1. Router, switches y AP; esperar que tengan enlace/SSID.
2. HOST; comprobar Ethernet físico Up y enlace al switch.
3. Iniciar SRV-01 y esperar que permita sesión y que los servicios de abajo estén Running.
4. Conectar/iniciar clientes cuando Server esté disponible. En Wi-Fi elegir TFI-Administracion o TFI-Soporte, también en la pantalla de inicio de sesión.

## 3. Comprobar Server y enlace antes de presentar

**SRV-01, PowerShell como administrador:**

```powershell
Get-Service NTDS,DNS,Netlogon,DHCPServer,W3SVC,LanmanServer
```

Esperado: los seis servicios Running. Si alguno no está activo, registrar su estado antes de continuar; no recrear roles o bosque.

```powershell
ping -n 2 192.168.50.1
```

```powershell
Get-NetNeighbor -InterfaceAlias "Ethernet" -IPAddress 192.168.50.1 | Format-Table IPAddress,LinkLayerAddress,State
```

Esperado: MAC no nula para .1. Reachable confirma resolución reciente; Stale significa entrada conocida sin comprobación reciente, no una falla automática. MAC00-00-00-00-00-00, Incomplete/Unreachable requieren revisión. **El ping puede expirar aun cuando ARP y los servicios funcionan.** «Destination host unreachable» recibido desde .10 no es respuesta exitosa del router.

## 4. Comprobar cliente y servicios

**CLIENTE, PowerShell normal:**

```powershell
ipconfig /all
```

| Campo | Administración | Soporte |
|---|---|---|
| IPv4 esperada | 192.168.50.20–49 | 192.168.50.80–109 |
| Máscara | 255.255.255.192 | 255.255.255.192 |
| Gateway | 192.168.50.1 | 192.168.50.65 |
| DNS y servidor DHCP | 192.168.50.10 | 192.168.50.10 |

Sin «Duplicado» ni APIPA169.254.x.x. La IP exacta de cada cliente puede cambiar; no fijar .81/.84 manualmente.

```powershell
Test-NetConnection 192.168.50.10 -Port 80
```

```powershell
Test-NetConnection 192.168.50.10 -Port 445
```

Esperado TcpTestSucceeded True en ambos. Si una prueba fue anterior a una recuperación, repetirla para conocer el estado actual.

```powershell
Resolve-DnsName SRV-01.tecno.test -Type A
```

```powershell
whoami
```

El nombre debe resolver a .10 y la cuenta debe ser la del área. Abrir http://intranet.tecno.test y, en Explorador, \\SRV-01\Comun y la carpeta de sector. ADM ve A:/Z:; SOP S:/Z:. Comprobar también rechazo de la carpeta ajena con cuenta común; no usar Administrator para demostrar permisos de alumno.

## 5. Si la VM no encuentra el gateway: recuperación ASIX

Aplicar si SRV-01 tiene ARP Incomplete/Unreachable, después de verificar cableado. Avisar que el corte de enlace interrumpe servicios unos segundos; nadie debe estar editando/copiando archivos en ese momento.

**HOST, PowerShell como administrador; fuera de SRV-01:**

```powershell
Get-NetAdapter -Name "Ethernet" | Format-List Name,InterfaceDescription,Status
```

Debe decir **ASIX USB to Gigabit Ethernet Family Adapter**. Si dice Microsoft Hyper-V Network Adapter, está en la VM equivocada; no continuar ahí. Si el nombre físico no es Ethernet, identificarlo antes de cambiar el comando.

```powershell
Restart-NetAdapter -Name "Ethernet" -Confirm:$false
```

Esperar recuperación del enlace y repetir pasos3/4. Esta intervención recuperó ARP externo en dos episodios; no se aplica automáticamente cada vez que falla una carpeta. Si no funciona, registrar salida y revisar configuración del conmutador, rutas y capturas; no desactivar firewalls ni repetir reinicios en bucle.

Solo si es necesario revisar la conexión virtual, en **HOST**:

```powershell
Get-VMSwitch -Name "vSwitch-ADM" | Format-List Name,SwitchType,NetAdapterInterfaceDescription
```

```powershell
Get-VMNetworkAdapter -VMName "SRV-01" | Format-List Name,SwitchName,Status
```

```powershell
Get-VMNetworkAdapterVlan -VMName "SRV-01"
```

Esperado External sobre ASIX, VM en vSwitch-ADM/Ok y Untagged. No seleccionar Default Switch/WSL ni crear otro switch para ocultar el fallo.

## 6. Si 80 funciona pero 445 no

No asumir permisos: todavía no se estableció transporte SMB. Revisar en **SRV-01**:

```powershell
Get-Service LanmanServer
```

```powershell
Get-NetTCPConnection -State Listen -LocalPort 445
```

Comparar Test-NetConnection .10 puerto445 desde HOST y CLIENTE. Revisar reglas/perfiles/alcances antes de modificar firewall. En el segundo incidente, DomainAuthenticated, regla FPS-SMB-In-TCP habilitada en todos perfiles/Any y listener445 se comprobaron; no se agregó otra regla ni se cambiaron ACL.

Para localizar solicitudes, Wireshark en SRV-01: doble clic en Ethernet para capturar y **filtro de visualización en barra superior**, adaptado a IP actual:

```text
tcp.port == 445 && ip.addr == 192.168.50.84
```

No pegar esa sintaxis en el filtro de captura inicial (es distinto). Mientras captura, el cliente repite Test-NetConnection. Detener y analizar. SYN→SYN/ACK→ACK prueba establecimiento TCP; no autenticación ni acceso al archivo. Un FIN del cliente tras esta prueba es compatible con cierre de una conexión de sondeo; RST posterior aislado no demuestra ataque. Falta de paquetes no identifica por sí sola el punto de bloqueo sin controlar interfaz/filtro y hora.

## 7. Si la carpeta UNC abre pero Z: sigue fallando

**CLIENTE, sesión normal del usuario, sin administrador:** cerrar ventanas/archivos del recurso y comprobar:

```powershell
net use
```

Abrir **\\SRV-01\Comun** en Explorador. Si funciona y Z: corresponde a ese recurso pero está trabada, retirar únicamente ese mapeo:

```powershell
net use Z: /delete
```

```powershell
gpupdate /force
```

Cerrar sesión y volver a entrar con la cuenta de dominio para que GPO restaure Z:. Para S: usar el mismo criterio verificando primero que corresponde a \\SRV-01\Soporte. No eliminar todos los mapeos/credenciales ni crear conexión manual para presentarla como GPO.

Si la ruta UNC tampoco abre, volver al paso4/6: no borrar mapeos ni tocar permisos hasta conocer conectividad, nombre y error completo.

## 8. Si reaparecen IP duplicada o falta DHCP

No insistir con renovaciones hasta agotar el pool. Consultar en **SRV-01**:

```powershell
Get-DhcpServerv4ScopeStatistics -ScopeId 192.168.50.64 | Format-List Free,InUse,PercentageInUse
```

```powershell
Get-DhcpServerv4Lease -ScopeId 192.168.50.64 -BadLeases
```

Conservar eventos4199 del cliente y registrar interfaz/IP. Hubo6 concesiones Active y24 Declined, limpieza específica y recuperación; no es normal tener24 conflictos con pocos clientes. Procedimiento y límites en [DHCP](07-dhcp-relay.md). **La limpieza no forma parte del arranque rutinario**: investigar/aislar y respaldar primero. No borrar Active, ampliar rango ni apagar detección de duplicados para ocultarlo.

## 9. Listo para la defensa y apagado

- Server responde desde ambos sectores, TCP80/445, nombre DNS correcto y cuentas comunes.
- Unidades correctas, creación/lectura/borrado propios y rechazo del otro sector.
- Conservar capturas/CSV/gpresult locales, sin mostrar claves; si la falla reaparece, guardar contexto y admitir causa aún en revisión.
- Hacer ensayo de arranque completo con tiempo. Si ASIX vuelve a requerir reinicio, evaluar controlador u otro adaptador antes del día de presentación; no cambiar infraestructura a último momento sin repetir pruebas afectadas.
- Al terminar: guardar trabajo, apagar Windows Server normalmente, esperar VM Off, apagar HOST y después red. No resetear equipos ni borrar archivos AVHDX.

Ver [estado vigente](estado.md), [incidente posterior al cierre](../evidencias/2026-11-30-recuperacion-smb.md) y [respaldos](respaldos-recuperacion.md).
