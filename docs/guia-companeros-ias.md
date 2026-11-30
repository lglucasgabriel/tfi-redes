# Conectar tu PC al TFI y probar con tu IA

Guía vigente al 30/11/2026. Para integrantes que llegan con sus PC de Administración o Soporte. Se puede entregar este Markdown a otra IA: primero leer el contexto y después trabajar **solo en la PC del compañero**, una etapa por vez, pidiendo resultados antes de concluir que funciona.

## 1. Quién hace qué

| Equipo | Dirección | Función |
|---|---|---|
| **SRV-01, Windows Server virtual** | **192.168.50.10 fija** | Entrega IP por DHCP, resuelve DNS, administra el dominio, carpetas e intranet |
| WR850N, lado Administración (WAN) | 192.168.50.1 | Gateway de Administración; enruta entre ambos sectores |
| WR850N, lado Soporte (LAN) | 192.168.50.65 | Gateway de Soporte; hace DHCP Relay hacia .10 |
| WA830RE, AP Administración | 192.168.50.2 | Wi-Fi TFI-Administracion, conectado al switch ADM |
| Mercusys, AP Soporte | 192.168.50.66 | Wi-Fi TFI-Soporte, conectado por LAN al sector SOP; WAN vacía |
| Switches ADM/SOP no administrables | No necesitan IP de cliente para funcionar | Agregan puertos dentro del sector; no entregan IP ni hacen relay |

**El DHCP lo maneja el Server .10, no el WR850N.** En Administración el cliente llega al servidor en su misma LAN; en Soporte el router reenvía la solicitud como relay. El servidor elige el ámbito SOP porque el relay identifica esa red con giaddr .65, comprobado en captura.

SRV-01 corre dentro de Hyper-V en la PC anfitriona existente. Host y VM tienen IP distintas; no copiar .10 al host ni a los compañeros. La PC anfitriona debe estar encendida y **SRV-01 iniciada** para que funcionen DHCP/DNS/dominio. El laboratorio no ofrece salida a Internet: el aviso «sin Internet» no prueba avería.

## 2. Dónde conectarse

```text
Switch Administración ── WAN WR850N
                            LAN amarillo ── Switch Soporte ── PC Soporte

PC Administración y host/Server → switch Administración
WA830RE → switch Administración → Wi-Fi TFI-Administracion
Mercusys por LAN → sector Soporte → Wi-Fi TFI-Soporte
```

El switch SOP adicional fue conectado según informó el operador; modelo/puertos exactos y nuevas pruebas se deben registrar. El Mercusys puede seguir por LAN directo al WR850N o pasar por LAN al switch SOP; ambas conexiones pertenecen a Soporte. No conectarlo por WAN. **No unir switch ADM y switch SOP entre sí**, ni switch ADM a LAN amarillo WR850N. Usar un solo uplink del nuevo switch SOP al router.

Elegí el sector antes de conectar. No todos van al mismo switch. Durante las pruebas, desconectá Wi-Fi doméstico, VPN y otras redes ajenas que puedan cambiar rutas/DNS. Si usás cable al laboratorio, no hace falta asociarte además al AP. Si usás Wi-Fi, comprobá el SSID del sector.

## 3. Dejar IP y DNS en automático

En la PC del compañero (no dentro del Server):

1. Abrí **Run / Ejecutar** y escribí `ncpa.cpl`.
2. Identificá **Ethernet** si vas por cable o **Wi-Fi** si vas por radio. El nombre puede ser Ethernet 2 u otro: usar el real.
3. Clic derecho → **Properties / Propiedades**.
4. Seleccioná **Internet Protocol Version 4 (TCP/IPv4)** → **Properties**.
5. Marcá **Obtain an IP address automatically** y **Obtain DNS server address automatically**.
6. **OK → Close** y esperá unos segundos.

En la PC anfitriona de Hyper-V la interfaz del laboratorio se llama **vEthernet (vSwitch-ADM)**; esa excepción no obliga a crear Hyper-V en las PC nuevas. No tocar vEthernet Default Switch/WSL ni cambiar la NIC fija .10 del Server. No desactivar IPv6, firewall ni seguridad de Windows para conectar.

Si hace falta renovar, en la PC cliente ejecutar **solo la línea que corresponde al nombre de su adaptador**:

```powershell
# Solo para cliente por cable llamado Ethernet
ipconfig /renew "Ethernet"
```

```powershell
# Solo para cliente inalámbrico llamado Wi-Fi
ipconfig /renew "Wi-Fi"
```

No renovar/reconfigurar adaptadores de SRV-01 por estas instrucciones. No asignar manualmente IP repetidas. El servidor elige una dirección libre: no hay que poner .20, .80 ni .10 a mano.

## 4. Qué buscar en ipconfig /all

Ejecutá en la PC cliente:

```powershell
ipconfig /all
```

Buscá la sección del **adaptador realmente conectado**. El comando muestra varios adaptadores, no una única configuración universal. Los que dicen **Media disconnected / medios desconectados** no transportan la prueba. Microsoft Wi-Fi Direct, Default Switch y WSL no son la conexión física del compañero al laboratorio.

### Valores esperados por sector

| Campo | Administración | Soporte |
|---|---|---|
| DHCP Enabled / DHCP habilitado | Yes / Sí | Yes / Sí |
| IPv4 Address / Dirección IPv4 | **192.168.50.20 a 192.168.50.49** | **192.168.50.80 a 192.168.50.109** |
| Subnet Mask / Máscara | **255.255.255.192** | **255.255.255.192** |
| Default Gateway / Puerta de enlace | **192.168.50.1** | **192.168.50.65** |
| DHCP Server / Servidor DHCP | **192.168.50.10** | **192.168.50.10** |
| DNS Servers / Servidores DNS | **192.168.50.10** | **192.168.50.10** |
| Connection-specific DNS Suffix / Sufijo DNS de conexión | **tecno.test** | **tecno.test** |
| Lease / Concesión | Configurada inicialmente a 8 horas; los tiempos varían con renovación | Igual |

### Significado de cada campo

- **IPv4 Address es la IP de tu PC**, no la del servidor. Cada cliente tiene una diferente. Podés recibir .21 en ADM o .81 en SOP: esos son ejemplos, no asignaciones confirmadas. .20/.80 fueron las primeras concesiones observadas en otros equipos; no hay que copiarlas ni exigirlas.
- **192.168.50.10 es la IP de SRV-01**. Aparece en DHCP Server porque entregó tu concesión y en DNS Servers porque responde consultas de nombres. Que se repita ahí es correcto.
- **Default Gateway es tu puerta hacia la otra red**, no el servidor: .1 para ADM, .65 para SOP. El WR850N tiene ambas interfaces. No cambiar gateway del cliente a .10.
- **Subnet Mask /26** delimita el sector. ADM es .0–.63 y SOP .64–.127, pero clientes automáticos solo usan sus pools. .0/.63/.64/.127 son red/broadcast, no IP de PC.
- **DHCP Enabled Yes** indica que esta NIC está automática. Si aparece No, revisar IPv4 en esa NIC. **Autoconfiguration Enabled Yes** por sí solo no demuestra que recibió DHCP del Server.
- **Sufijo tecno.test** ayuda a completar nombres, pero **no demuestra que la PC ya esté unida al dominio**. Se recibe por DHCP también antes de la unión.
- **Lease Obtained/Expires** son fechas de obtención/expiración, no direcciones IP. No tiene que aparecer el número109 en ningún campo: es solo el límite superior del pool SOP.
- **Physical Address / Dirección física** es la MAC de la tarjeta, no una IP a cargar en el navegador. **ClientId/DUID/IAID** identifican cliente/interfaz; no son gateway ni DNS. No publicar identificadores personales innecesarios.
- **IPv6 fe80::...** es una dirección local al enlace. No reemplazar por ella los valores IPv4 anteriores ni desactivar IPv6 por verla. El laboratorio de estas pruebas usa IPv4.
- **Host Name / Nombre del host** identifica la PC. No copiar el nombre de otro equipo. El sufijo DNS principal puede estar vacío antes de unir al dominio, aunque el sufijo de conexión sea tecno.test.

### Qué indica un valor distinto

| Hallazgo | Interpretación y siguiente consulta |
|---|---|
| 169.254.x.x | Autoconfiguración sin concesión DHCP válida; revisar enlace/SSID, Server encendido y ámbito/relay con operador |
| 192.168.1.x con gateway192.168.1.1 | Probablemente red doméstica/ajena; identificar adaptador y SSID; no aceptar como laboratorio |
| 172.x en Default Switch/WSL | Red virtual local, no dirección esperada del cliente al laboratorio |
| .60 o .120 manual y DHCP No | Configuración de pruebas antiguas; clientes actuales deben pasar a automático |
| .10 como IPv4 del cliente | Conflicto con Server; corregir cliente a automático, no cambiar Server |
| SOP recibe .20–.49 o ADM .80–.109 | Revisar sector físico/SSID y posibles puentes; no cambiar máscara para ocultarlo |
| DNS1.1.1.1/8.8.8.8 | No es DNS del dominio; revisar adaptador/automático. No poner DNS público alternativo para tecno.test |
| DHCP Server distinto de .10 | Concesión no esperada; identificar emisor con operador antes de seguir |

El ping al propio IPv4 no comprueba comunicación con otro equipo. Un mensaje **Destination host unreachable** del router es error, aunque el resumen cuente4 recibidos.

## 5. Pruebas iniciales sin unir todavía el dominio

Primero informar el sector, edición Windows y sección correcta de ipconfig. Luego ejecutar **en la PC cliente**, una prueba por vez:

```powershell
Resolve-DnsName SRV-01.tecno.test -Type A
Resolve-DnsName _ldap._tcp.dc._msdcs.tecno.test -Type SRV
Resolve-DnsName intranet.tecno.test -Type A
```

Esperado A de Server e intranet→.10; SRV→srv-01.tecno.test puerto389. Estas consultas usan configuración normal del cliente. Si fallan, comparar con la siguiente consulta dirigida para diagnosticar DNS; no dar por arreglado el DNS normal solo porque la dirigida funcione:

```powershell
Resolve-DnsName SRV-01.tecno.test -Type A -Server 192.168.50.10
```

Probar transporte web/archivos:

```powershell
Test-NetConnection 192.168.50.10 -Port 80
Test-NetConnection 192.168.50.10 -Port 445
```

Leer **TcpTestSucceeded**, no solo PingSucceeded. TCP445 abierto no prueba permisos ni autenticación; TCP80 abierto no demuestra contenido correcto. En navegador abrir **http://intranet.tecno.test**: debe mostrar Intranet TecnoSoporte. No escribir credenciales en la página HTTP.

Si falla, pasar la salida exacta y no apagar firewall por consejo automático. Las reglas ICMP originales de ADM/SOP/Server siguen limitadas a .60/.120, anteriores a DHCP; por eso un ping puede fallar aunque DNS/web funcionen. Actualizarlas requiere IP actual y coordinación con operador. No cambiar las reglas del Server/router desde la IA de una PC cliente.

## 6. Unión al dominio y pruebas de usuarios

Solo después de IP/DNS/hora correctos y con autorización del dueño de esa PC. Windows debe admitir dominio (Pro/Education/Enterprise); Home no permite unión clásica. Ver edición:

```powershell
Get-CimInstance Win32_OperatingSystem | Select-Object Caption
```

La unión requiere credencial autorizada y reinicio; conservar acceso a la cuenta administrativa local y guardar trabajo. Coordinar nombre único antes de renombrar, no copiar el de otro equipo. Guía completa: [retomar con el equipo](retomar-con-equipo.md). No asumir autorización para cambiar todos los equipos por estar leyendo este archivo.

Después de unir a **tecno.test**, el operador mueve el objeto PC a **TFI2026/Equipos**. No mover SRV-01 fuera de Domain Controllers. Usuarios comunes ya creados:

| Sector | Cuentas | Grupo | Unidades previstas |
|---|---|---|---|
| ADM | TECNO\adm01, TECNO\adm02 | GG_Administracion | A: Administracion y Z: Comun |
| SOP | TECNO\sop01, TECNO\sop02, TECNO\sop03 | GG_Soporte | S: Soporte y Z: Comun |

Credenciales temporales compartidas privadamente, **no en este repositorio público**. Cambio inicial de contraseña indicado; mínimo12, complejidad, historial5. Bloqueo tras5 intentos/15min: no probar distintas claves repetidamente. DSRM no sirve para login normal. Los alumnos no necesitan ser Domain Admins ni conocer la clave de recuperación.

En sesión **del alumno**, no del administrador, verificar:

```powershell
whoami
gpresult /r /scope user
```

Esperado usuario TECNO del sector y TFI-Usuarios aplicada. Para GPO de equipo puede requerirse consulta elevada coordinada; no usar el informe de Administrator como si fuera del alumno. GPO TFI-Equipos debe bloquear pantalla tras300s de inactividad una vez aplicada al cliente. Mapeos se basan en grupo, no en IP; permisos también se basan en cuenta, no solo en sector físico.

| Cuenta de prueba | Administracion | Soporte | Comun |
|---|---|---|---|
| adm01/adm02 | Crear/modificar/borrar | Rechazado | Crear/modificar/borrar |
| sop01/sop02/sop03 | Rechazado | Crear/modificar/borrar | Crear/modificar/borrar |

Rutas **\\SRV-01\Administracion**, **\\SRV-01\Soporte**, **\\SRV-01\Comun**. Usar archivo nuevo sin datos personales. No demostrar la matriz con Administrator. Si se cambia de identidad, cerrar solo sesiones/credenciales del recurso de laboratorio coordinadamente; no ejecutar net use * /delete ni borrar conexiones personales indiscriminadamente. Primero cambiar contraseña temporal desde Windows antes de pruebas SMB en móviles.

## 7. Mensaje para pegar en la IA de cada compañero

Copiar este bloque junto con el enlace a esta guía o el Markdown descargado:

```text
Estoy conectando mi propia PC al laboratorio TecnoSoporte TFI2026.
Lee docs/guia-companeros-ias.md de este repositorio y guíame paso a paso.
Primero preguntame si estoy en Administración o Soporte, por cable o Wi-Fi,
y pedime la sección del adaptador conectado de ipconfig /all.
No presupongas que mi IP debe ser .20 o .80: son ejemplos de leases previas.
DHCP/DNS son SRV-01 192.168.50.10. ADM usa .20–.49/26, gateway .1;
SOP .80–.109/26, gateway .65 y relay en WR850N hacia .10.
Usá herramientas nativas de Windows y comprobá salidas antes de avanzar.
Explicame cuál es mi IPv4 y cuáles son gateway, DNS y DHCP Server.
Revisá DNS normal, web y TCP445 antes de proponer unión a tecno.test.
No configures Server/router/AP ni crees bosques, usuarios, shares o GPO:
ya están creados. No actives DHCP local ni NAT ni VLAN, no apagues firewall
ni IPv6, y no restaures/importes la VM. Si hace falta cambiar infraestructura,
pedí coordinación con el operador. Mis credenciales se entregan privadamente.
Antes de unir mi PC al dominio verificá edición compatible y mi autorización.
No declares permisos/GPO probados hasta verificar con mi cuenta de alumno.
Terminá con un informe corto: sector, IPv4/máscara/gateway/DNS/DHCP,
pruebas ejecutadas, resultados, errores exactos y siguiente paso pendiente.
```

## 8. Qué devolver al operador

No mandar contraseñas. Copiar esta ficha con salidas relevantes; anonimizar nombre personal/MAC si se publicará en Git:

```text
Equipo de prueba: PC-ADM-__ o PC-SOP-__ (etiqueta genérica)
Windows/edición:
Sector y cable/SSID:
Adaptador analizado:
DHCP habilitado:
IPv4 / máscara:
Gateway:
DHCP Server / DNS Servers / sufijo:
DNS A Server / SRV LDAP / A intranet:
TcpTestSucceeded80 / 445:
Intranet muestra contenido:
Unión al dominio (no intentada / completada / error):
Usuario genérico y cambio inicial:
Carpetas permitidas/rechazadas:
GPO/unidades/bloqueo (no probado o resultado):
Error exacto y hora:
```

Lo documentado antes de esta reunión: DHCP/relay en dos PC, DORA/giaddr y persistencia, DNS A/SRV/PTR, ACL/GPO configuradas e IIS desde Server/ADM. **Todavía no hay resultados de estas nuevas PC**. Switch SOP agregado informado pero nuevo cableado debe verificarse. Router se conserva WR850N; WR940N V6 consultado solo como candidato/reserva, no reemplazado. Las IAs deben distinguir esos hechos de cada prueba nueva.
