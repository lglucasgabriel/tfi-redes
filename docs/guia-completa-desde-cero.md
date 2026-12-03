# Guía integral: construir, comprender y practicar TecnoSoporte

Actualización: 03/12/2026. El autor informó aprobación del TFI con nota **8**. Esta guía reúne el montaje presentado y lo aprendido; la aprobación académica no elimina las limitaciones técnicas registradas.

## Cómo usar esta guía

- **Reconstruir desde cero:** seguir capítulos 1–12 en orden sobre equipos nuevos o un laboratorio vacío.
- **Usar el mismo servidor:** seguir [descarga e importación](servidor-compartido.md), sin volver a instalar AD ni recrear cuentas.
- **Estudiar y practicar:** capítulos 13–16 y [prácticas Packet Tracer](practicas-packet-tracer.md).
- **Retomar equipos existentes:** [rutina antifallo](rutina-antifallo-inicial.md). No ejecutar instrucciones de creación sobre servicios que ya existen.
- Las guías numeradas y las sesiones guardan detalles y cortes históricos. Para la secuencia actual prevalece este documento junto con [estado](estado.md).

## 1. Qué construimos y por qué

Dos departamentos con redes IPv4 distintas, unidos por un router. Un solo Windows Server centraliza identidades (AD DS), nombres (DNS), direcciones automáticas (DHCP), archivos (SMB), políticas (GPO) y una intranet (IIS). Los dos AP conectan móviles y clientes Wi-Fi a su sector; no asignan direcciones ni enrutan entre departamentos.

![Topología final suministrada por el autor](diagramas/topologia-final.png)

Los iconos Cisco/PC son equivalentes didácticos: el hardware real es TP-Link/Mercusys y los clientes cableados fueron portátiles. El Server-PT representa host físico + VM, que comparten un cable; no es otro servidor físico independiente.

### Inventario mínimo

| Elemento | Equipo real / función |
|---|---|
| R-01 | TP-Link TL-WR850N V3; WAN hacia ADM, LAN hacia SOP |
| SW-ADM | TL-SF1008D, 8 puertos 10/100, no administrable |
| SW-SOP | TL-SF1005D V14.0, 5 puertos 10/100, no administrable |
| AP-ADM | TL-WA830RE V2, modo Access Point |
| AP-SOP | MW325R(EU) V2, puente LAN/Wi-Fi, WAN vacía |
| Host | Windows con Hyper-V compatible, virtualización activada; RAM y disco para host y VM |
| SRV-01 | Server 2025 Standard Evaluation Desktop Experience; Gen2, 2 vCPU, 4GB RAM, disco virtual nominal60GB |
| Clientes | Dos ADM por LAN, uno SOP por LAN USB, uno SOP Wi-Fi; Windows Pro o edición con unión AD |
| Móviles | Android/iPhone, al menos uno en cada sector |

Descargar software e ISO desde proveedores oficiales y revisar licencias/evaluación. Windows Home no ofrece la unión clásica al dominio del proyecto. Reservar espacio para ISO, discos, checkpoints y exportación, además de RAM libre para el anfitrión. No conectar el laboratorio DHCP a una LAN doméstica/institucional ajena.

## 2. Plan IP que debe entenderse antes de configurar

Máscara común **255.255.255.192 = /26**: bloques de64 direcciones,62 hosts útiles.

| Campo | Administración | Soporte |
|---|---|---|
| Red (no asignable a equipo) | 192.168.50.0/26 | 192.168.50.64/26 |
| Hosts útiles | .1–.62 | .65–.126 |
| Broadcast (no asignable) | .63 | .127 |
| Gateway R-01 | .1 WAN | .65 LAN |
| AP gestión fija | .2 | .66 |
| Pool DHCP | .20–.49 | .80–.109 |
| DNS/DHCP central | 192.168.50.10 | 192.168.50.10 |

SRV-01: **192.168.50.10/26**, gateway **192.168.50.1**, DNS **192.168.50.10**, alternativo vacío. Host y clientes en DHCP al terminar la preparación. .11 fue una reserva de diseño, no dirección aplicada. Las concesiones pueden cambiar: no asignar una IP por persona ni suponer que las de Packet Tracer coincidirán siempre con las físicas.

## 3. Cableado y encendido

Con equipos identificados y fuentes correctas:
1. WAN R-01 → SW-ADM.
2. Adaptador Ethernet del host Hyper-V → SW-ADM.
3. AP-ADM Ethernet → SW-ADM.
4. Dos clientes ADM → SW-ADM.
5. Un puerto LAN amarillo R-01 → SW-SOP.
6. AP-SOP **LAN** → SW-SOP; WAN del Mercusys vacía.
7. Cliente SOP por adaptador USB Ethernet → SW-SOP, Wi-Fi desconectado para las pruebas.
8. Otro cliente SOP y móvil SOP → Wi-Fi AP-SOP. Móvil ADM → Wi-Fi AP-ADM.

Son **8 enlaces Ethernet** (5 ADM y3 SOP). No sumar otro cable por la VM ni unir directamente ambos switches. Los números exactos de bocas físicas no están documentados; etiquetar ambos extremos y registrar los que se elijan. Cableado Cat5e/6 en buen estado, sin afirmar certificación no medida.

Configurar router/AP inicialmente aislados; encender red, host, VM y clientes en ese orden. Al terminar, apagar normalmente Windows Server, esperar VM Off, apagar host y retirar equipos.

## 4. Router central y AP

Los menús dependen del firmware. Leer [router y limitación real](02-routers.md) antes de aplicar.

### R-01 TL-WR850N
1. Acceder por cable a su IP actual, con PC en la misma subred. Guardar respaldo privado.
2. Modo Router. LAN **.65/26**; cambiar la IP temporal de la PC si hace falta para recuperar el panel.
3. WAN Static IP **.1/26**, sin VLAN, sin NAT ni Full-cone NAT. No hay proveedor de Internet.
4. Ambas redes quedan directamente conectadas: no agregar rutas estáticas entre ellas.
5. En el laboratorio se desactivó **solo SPI IPv4** porque bloqueaba el recorrido ADM→SOP; Windows Firewall se mantuvo activo. No trasladar esta concesión a una WAN pública.
6. DHCP de LAN: seleccionar **DHCP Relay**, Remote Server Address **192.168.50.10**. No usar DHCP Server local. Wi-Fi de R-01 no se usa.
7. Guardar, reabrir y comprobar persistencia.

**Limitación no resuelta documentalmente:** el firmware rechazó gateway WAN0.0.0.0; se guardó .10 para aceptar el formulario. SRV-01 no es router ni salida a Internet. No presentar ese valor como diseño correcto; revisar tabla efectiva y tratamiento de ruta por defecto en cada réplica. Si otro firmware no permite NAT off o relay, detenerse y documentar la incompatibilidad: Packet Tracer no demuestra capacidad del equipo real.

### AP-ADM
[Detalle WA830RE](03-ap-administracion.md): Access Point, IP .2/26, gateway gestión .1, DHCP Disable; SSID TFI-Administracion, canal1,20MHz, WPA2-PSK/AES y contraseña nueva privada; WPS desactivado.

### AP-SOP
[Detalle Mercusys](04-ap-soporte.md): IP LAN Manual .66/26; DHCP OFF; SSID TFI-Soporte, canal11,20MHz; WPA2-PSK/AES como ajuste objetivo que debe verificarse en el panel real. Invitados/WDS/aislamiento AP apagados para el laboratorio; revisar WPS según menú. Conexión LAN hacia SW-SOP, WAN sin cable. Guardar y volver a entrar por .66. La evidencia histórica no verificó todos los controles de seguridad de este firmware.

**Checkpoint:** con dos PC temporalmente configuradas con IP libre en cada /26, probar comunicación bidireccional y conservar origen en captura. Ping puede requerir regla ICMP limitada en destino; no apagar firewall completo. Elegir IP manual fuera de pools y verificar que esté libre. Volver a automático al activar DHCP.

## 5. Hyper-V e instalación limpia

Solo para crear desde cero; para copia existente usar [importación](servidor-compartido.md).
1. Activar virtualización en UEFI/BIOS si es necesario y característica Hyper-V; reiniciar host.
2. Hyper-V Manager → Virtual Switch Manager → New → **External** → seleccionar Ethernet físico del laboratorio. Nombre **vSwitch-ADM**, permitir compartir con sistema operativo de administración. Sin VLAN.
3. La IP del host pasa por **vEthernet (vSwitch-ADM)**; no duplicarla en Ethernet físico. Default Switch/WSL no son la red del TFI.
4. New → Virtual Machine → SRV-01 → Generation2 →4096MB → vSwitch-ADM → VHDX60GB → ISO oficial Server2025. En Settings → Processor:2.
5. Instalar **Standard Evaluation (Desktop Experience)**, crear contraseña administrativa privada. Renombrar Windows a SRV-01 y reiniciar.
6. En ncpa.cpl del invitado → Ethernet → IPv4, colocar la configuración fija del capítulo2. Mantener una sola NIC de datos.
7. Corregir fecha/hora; zona Argentina Standard Time. Comprobar hora real, no solo zona.
8. Revisar acceso desde host y ambos sectores antes de instalar servicios.

Con4GB puede fallar el arranque si falta RAM libre en host; cerrar aplicaciones o ajustar recursos disponibles. No borrar AVHDX ni checkpoints a mano. [Detalles de virtualización](05-virtualizacion.md).

## 6. Active Directory y DNS

En SRV-01, Server Manager:
1. **Manage → Add Roles and Features → Role-based** → servidor local → **Active Directory Domain Services**, incluir herramientas → Install.
2. Notificación → **Promote this server to a domain controller** → **Add a new forest**, dominio **tecno.test**.
3. DNS y Global Catalog, NetBIOS **TECNO**, contraseña DSRM privada. Revisar prerrequisitos, instalar y reiniciar.
4. Entrar como administrador del dominio; no volver a crear bosque al retomar.
5. **Tools → DNS**: comprobar zona tecno.test y registros SRV del DC.
6. Zona directa → New Host (A): **intranet →192.168.50.10**. Comprobar srv-01 →.10.
7. Crear zona inversa IPv4 para192.168.50, AD integrada y actualizaciones seguras; PTR10→srv-01.tecno.test. Zona inversa /24 no cambia interfaces /26.

Validar en PowerShell:
~~~powershell
Get-Service NTDS,DNS,Netlogon
Resolve-DnsName srv-01.tecno.test -Server 192.168.50.10
Resolve-DnsName _ldap._tcp.dc._msdcs.tecno.test -Type SRV -Server 192.168.50.10
~~~
DNS traduce **nombres** a direcciones mediante registros; no crea páginas ni concede acceso. A corresponde a IPv4, no a “clase A”. Varios nombres pueden apuntar a .10. Mantener DNS de clientes en .10, no sustituirlo por DNS público para resolver AD. [Detalle y puertos](06-dominio-dns.md).

## 7. DHCP central y relay

En Server Manager → Add Roles → **DHCP Server**, instalar, completar post-install y autorizar en AD.
Tools → DHCP → servidor → IPv4 → New Scope:
- LAN-ADM: inicio192.168.50.20, fin192.168.50.49, máscara /26,8h.
- LAN-SOP: inicio192.168.50.80, fin192.168.50.109, máscara /26,8h.
- En cada Scope Options:003Router .1 ADM/.65 SOP;006DNS .10;015Domain Name tecno.test.
- Revisar y activar ambos ámbitos.

La solicitud ADM llega como broadcast al servidor por SW-ADM. La de SOP llega al router .65 y el relay la reenvía al servidor; **giaddr .65** permite elegir el ámbito SOP. El AP solo transporta las tramas. DHCP asigna configuración, no une al dominio.

Cliente → IPv4/DNS automático, renovar solo adaptador de laboratorio:
~~~powershell
ipconfig /all
ipconfig /renew "Ethernet"
~~~
Sustituir Ethernet por el alias real. No renovar ni cambiar a DHCP la NIC fija del servidor.
En SRV-01:
~~~powershell
Get-DhcpServerv4Scope
Get-DhcpServerv4ScopeStatistics
Get-DhcpServerv4Lease -ScopeId 192.168.50.64
~~~
Esperado: dirección del pool correcto, máscara /26, gateway por sector y DNS/DHCP .10. Capturar DORA: Discover, Offer, Request, ACK. Una renovación puede no mostrar los cuatro mensajes iniciales. [Comandos de creación y diagnóstico](07-dhcp-relay.md).

## 8. OU, usuarios y grupos desde Tools

Tools → **Active Directory Users and Computers**:
1. En tecno.test → New → Organizational Unit: **TFI2026**.
2. Dentro, crear **Usuarios**, **Grupos**, **Equipos**.
3. Grupos → New → Group: **GG_Administracion** y **GG_Soporte**, ambos **Global / Security**.
4. Usuarios → New → User: adm01,adm02,sop01,sop02,sop03. UPN correspondiente @tecno.test. Contraseñas privadas que cumplan política y cambio inicial según ensayo.
5. Abrir grupo → Members → Add → cuentas → Check Names. ADM al primero, SOP al segundo. No agregar a Domain Admins.
6. Mantener SRV-01 en Domain Controllers; no moverlo a Equipos.

## 9. Carpetas, NTFS y Share paso a paso

Crear C:\Datos\Administracion, C:\Datos\Soporte y C:\Datos\Comun.
Para **cada carpeta nueva**:
1. Properties → Security → Advanced → Disable inheritance → **Convert inherited permissions**.
2. Mantener Administrators y SYSTEM con Full Control. Revisar/quitar concesiones amplias Users/Everyone/CREATOR OWNER de esa carpeta nueva. No modificar ACL de C: entero.
3. Add → Select a principal → grupo → Check Names; Allow **Modify**, applies to this folder, subfolders and files.
4. Properties → Sharing → Advanced Sharing → Share this folder, nombre igual a la carpeta.
5. Permissions: Administrators Full Control; grupo(s) **Change + Read**. Sin Everyone ni Deny general.

| Carpeta | Grupos con NTFS Modify y Share Change |
|---|---|
| Administracion | GG_Administracion |
| Soporte | GG_Soporte |
| Comun | Ambos |

**NTFS y Share definen quién y qué puede hacer.** NTFS se aplica localmente y por red; Share solo al acceso compartido. Por red, ambos deben permitir la operación.
- Share Change + NTFS Read → lectura.
- Share Read + NTFS Modify → lectura por red.
- Usuario con NTFS Read y grupo con NTFS Modify → los Allow se suman: conserva Modify si no hay otras restricciones.
- Un permiso de lectura directo no “recorta” uno de modificación del grupo.
- Modify permite crear/editar/borrar; Full Control agrega control sobre permisos. Propietario, herencia y Deny pueden modificar el resultado: consultar **Advanced → Effective Access**, más los permisos Share.
- A:/S:/Z: son mapeos, no particiones ni barreras de seguridad.

Probar con usuarios comunes, nunca solo Administrator: cada sector crea/abre/edita/borra su archivo y uno común; el sector ajeno debe rechazar acceso. Cambiar membresía requiere nueva sesión para renovar token. Cerrar archivos y conexiones específicas antes de alternar credenciales al mismo servidor. [Matriz y verificaciones](08-usuarios-permisos.md).

## 10. Clientes de dominio y móviles

Cliente Windows compatible:
1. Verificar IP, DNS .10 y hora.
2. Win+R → sysdm.cpl → Computer Name → Change → Domain **tecno.test**.
3. Usar credencial autorizada para unir equipo; no confundirla con la cuenta común de uso diario. Reiniciar.
4. En ADUC, mover el objeto de PC a TFI2026/Equipos.
5. Entrar con **TECNO\adm01** o cuenta SOP correspondiente; completar cambio de contraseña si se exige.
6. Probar Win+R → \\SRV-01\Comun y recurso propio. La ubicación del cable determina IP; la cuenta/grupo determina permisos.

Móvil:
- Asociarse al SSID del sector, comprobar IP y abrir http://intranet.tecno.test (si su resolución funciona) y por IP para separar DNS/HTTP.
- iPhone: Archivos → Explorar → menú → Conectarse al servidor → smb://192.168.50.10 → Usuario registrado.
- Android/CX: Red → Nueva ubicación → Remoto → SMB → servidor192.168.50.10 → credencial de dominio (TECNO\usuario o campos dominio/usuario si la app los separa).
- Abrir Comun y sector propio; comprobar rechazo ajeno. Subir una imagen de prueba y abrirla desde una PC.
- Si hay cambio de contraseña pendiente, resolverlo primero en Windows.
Los móviles no se unieron al dominio. Subir archivos a SMB no significa que el teléfono esté sirviendo una carpeta propia por SMB. [Clientes/móviles](09-clientes-moviles.md).

## 11. GPO desde Tools → Group Policy Management

Crear/vincular:
- **TFI-Usuarios** en OU Usuarios.
- **TFI-Equipos** en OU Equipos.

TFI-Usuarios → Edit → User Configuration → Preferences → Windows Settings → Drive Maps → New Mapped Drive:
| Letra | Location | Targeting |
|---|---|---|
| A: | \\SRV-01\Administracion | User in group TECNO\GG_Administracion |
| S: | \\SRV-01\Soporte | User in group TECNO\GG_Soporte |
| Z: | \\SRV-01\Comun | Sin filtro de sector |

Action Update, Reconnect, sin credenciales embebidas. Common → Item-level targeting → Targeting → New Item → Security Group → seleccionar grupo con buscador y **Check Names**, User in group. No Computer in group.

TFI-Equipos → Computer Configuration → Policies → Windows Settings → Security Settings → Local Policies → Security Options → **Interactive logon: Machine inactivity limit =300 segundos**.

Default Domain Policy → Computer Configuration → Policies → Windows Settings → Security Settings → Account Policies: mínimo12,complejidad,history5;lockout5 intentos,duración15min,ventana15min. Son valores del laboratorio. No bloquear la cuenta administrativa de trabajo durante una demostración.

En cliente, desde su sesión:
~~~powershell
gpupdate /force
gpresult /r
gpresult /h "$env:USERPROFILE\Documents\TFI-gpresult.html" /f
~~~
Abrir HTML. Para evidencia de equipo, consola elevada y gpresult /scope computer /r. Verificar aplicación real, no solo “comando exitoso”. Si no aparece TFI-Equipos, revisar OU del **objeto PC**, vínculo y filtrado. El material revisado no acredita de forma completa la mitad equipo en todos los clientes; no dar esa cobertura por supuesta. [Detalle](10-gpo.md).

## 12. IIS, monitoreo, evidencias y respaldo

### IIS
1. Add Roles → Web Server (IIS) y Management Tools.
2. Crear C:\TFI\Intranet y copiar [index.html](../recursos/intranet/index.html).
3. Tools → IIS Manager → Sites → detener Default Web Site si ocupa80.
4. Add Website: TFI-Intranet, ruta anterior, HTTP80, All Unassigned, host name vacío para replicar el ensayo.
5. Asegurar lectura de contenido para identidad del sitio, sin dar modificación a usuarios comunes.
6. Probar localhost, http://192.168.50.10 y http://intranet.tecno.test en ambos sectores y móviles. HTTP es demostrativo, sin TLS. No publicar respaldos como raíz web.

### Rendimiento y eventos
Tools → Performance Monitor → Monitoring Tools → Performance Monitor → +:
- Processor o Processor Information → % Processor Time → _Total.
- Memory → Available MBytes (sin instancia es normal).
- Network Interface/Network Adapter → Bytes Total/sec → adaptador activo.

Generar tráfico web/archivos, observar y capturar con leyenda y escala. Escalas distintas no son magnitudes comparables.
~~~powershell
Get-Service NTDS,DNS,Netlogon,DHCPServer,W3SVC
Get-WinEvent -FilterHashtable @{LogName='System';Level=2,3;StartTime=(Get-Date).AddHours(-2)} -MaxEvents 15 | Format-List TimeCreated,Id,ProviderName,Message
~~~
Usar [script de disponibilidad](../scripts/Medir-Disponibilidad.ps1) tras revisar parámetros. Diez respuestas200 prueban esa ventana, no uptime histórico.

### Captura HTTP/SMB
En SRV-01 elevado:
~~~powershell
New-Item -ItemType Directory C:\TFI\Evidencias -Force
$tfiCaptura = "C:\TFI\Evidencias\HTTP-SMB-$(Get-Date -Format yyyyMMdd-HHmmss)"
pktmon start --capture --pkt-size 0 --file-name "$tfiCaptura.etl"
~~~
Cliente: cargar intranet y copiar/abrir archivo propio en recurso autorizado; luego servidor:
~~~powershell
pktmon stop
pktmon etl2pcap "$tfiCaptura.etl" --out "$tfiCaptura.pcapng"
~~~
Comprobar sintaxis disponible con pktmon help en su versión. Aquí0 solicita paquete completo; la captura original usó512 bytes y estaba truncada. Abrir PCAPNG en Wireshark:
- Filtro **de visualización arriba**: http
- tcp.port == 445
- smb2.cmd == 8 || smb2.cmd == 9
- HTTP GET +200; SMB Read/Write con archivo real y respuesta.
Filtro de captura usa otra sintaxis: tcp port 445, no tcp.port ==445.
No interpretar duplicados de múltiples componentes Pktmon como pérdida real ni Write a srvsvc como escritura de archivo de usuario. Proteger capturas con datos/identidades.

### Respaldo
Servidor:
~~~powershell
$tfiRespaldo = "C:\TFI\Respaldos\Cierre-$(Get-Date -Format yyyyMMdd-HHmmss)"
New-Item -ItemType Directory "$tfiRespaldo\GPO" -Force
Backup-GPO -All -Path "$tfiRespaldo\GPO"
Export-DhcpServer -File "$tfiRespaldo\DHCP.xml" -Leases
~~~
Copiar fuera de la VM. Apagar invitado, esperar Off y exportar desde **host** a destino nuevo con espacio:
~~~powershell
Export-VM -Name "SRV-01" -Path "D:\TFI-Respaldos\Exportacion-Nueva"
~~~
Preservar toda la exportación, incluidos discos diferenciales si existen. Checkpoint no es respaldo. Probar recuperación aislada; no afirmar restauración solo porque terminó Export. [Copia compartida](servidor-compartido.md).

## 13. Packet Tracer reproducible

Seguir [práctica completa](practicas-packet-tracer.md): construir topología, configurar router desde cero, DHCP/DNS/HTTP, Wi-Fi, pings, ARP y simulación ICMP. El archivo .pkt puede estar en [Drive](servidor-compartido.md); no se comprobó el inventario remoto. No se añadió un .pkt binario a Git en esta actualización.

## 14. Teoría que explica nuestro montaje

| Concepto | Aplicación al TFI |
|---|---|
| IP | Identifica interfaz en una red lógica; máscara separa red/host |
| Gateway | Router local para destinos fuera de subred; .1 ADM/.65 SOP |
| ARP | Obtiene MAC para IPv4 del siguiente salto local; en destino remoto aprende la MAC del gateway |
| Switch | Aprende MAC origen por puerto; reenvía por tabla MAC, difunde broadcast/desconocido dentro de la LAN |
| Router | Elige salida con tabla de rutas; cambia trama/MAC y reduce TTL; sin NAT mantiene IP origen/destino |
| NAT | Traduce direcciones; no se necesita para enrutar nuestras dos subredes privadas |
| ICMP | Control/diagnóstico; ping Echo Request8 y Reply0, sin puertos TCP/UDP |
| DHCP | Configuración automática DORA; servidor .10, relay solo interfaz SOP del router |
| DNS | Nombre→IP; DNS exitoso no demuestra HTTP ni permisos |
| AD / OU / grupo | Identidades / organización y alcance GPO / membresía para permisos |
| SMB | Protocolo de archivos; TCP445. NTFS y Share controlan acciones por red |

**Topología:** estrella en cada switch e interconexión jerárquica por router. La NIC no tiene un campo universal que revele toda la topología; ipconfig /all muestra configuración y MAC, no distribución física completa. Se demuestra siguiendo cables y puertos y contrastando diagrama/Packet Tracer Physical.

**Normas:** Ethernet IEEE802.3, Fast Ethernet100Mbps802.3u; Wi-Fi802.11b/g/n en AP2.4GHz; WPA2/AES asociado a802.11i. Capacidad máxima del adaptador no demuestra velocidad negociada. Cableado T568A/B es nomenclatura TIA, no IEEE; no afirmar certificación de cables no medida.

**CSMA/CD:** Ethernet compartida/half dúplex histórica. No funciona como mecanismo de acceso en Ethernet conmutada full dúplex. **CSMA/CA:** Wi-Fi comparte medio, usa escucha/espera/backoff y confirmaciones cuando corresponde; no garantiza cero colisiones.

**Dominios:** dos de broadcast, uno por sector (sin VLAN). Conteo didáctico:8 segmentos Ethernet independientes y2 medios Wi-Fi compartidos =10 al incluir radio; si la pregunta solo cuenta enlaces cableados,8. No sumar las dos puntas del mismo cable. En full dúplex no hay colisiones efectivas; Wi-Fi es medio compartido por canal/cobertura, no un dominio por cliente.

## 15. Diagnóstico por capas, sin romper lo que funciona

1. **Enlace:** fuente, cable, luces, SSID correcto, adaptador activo. Evitar dos interfaces de laboratorio simultáneas durante diagnóstico.
2. **IP:** ipconfig /all. 169.254 indica falta de configuración DHCP válida; Duplicate indica conflicto, no contraseña.
3. **Gateway y red:** IP/máscara por sector; ping puede fallar por firewall aunque TCP funcione.
4. **Transporte:** Test-NetConnection 192.168.50.10 -Port 80 y -Port 445.
5. **Nombre:** si IP funciona pero nombre no, revisar DNS .10 y Resolve-DnsName.
6. **Identidad:** whoami /groups, cuenta de dominio, reloj, cambio inicial pendiente.
7. **Permisos:** UNC directa y ACL NTFS/Share; mapeo de letra es otro problema.
8. **GPO:** OU correcta, vínculo, gpresult, sesión nueva tras cambiar grupo.

### Fallos que sí ocurrieron
- **DHCP SOP agotado por BAD_ADDRESS:**6 activas+24Declined, no30usuarios. Desconectar enlace sospechoso, conservar evidencias/export DHCP, corregir conflicto antes de limpiar solo BadLeases. Reaparición coincidió con USB Ethernet de cliente; causa interna no demostrada. No desactivar detección de duplicados ni poner IP aleatoria. [Procedimiento específico](07-dhcp-relay.md).
- **ASIX/vSwitch:** reiniciar adaptador físico del host recuperó ARP externo de VM en una ocasión. Es disruptivo; comprobar primero y ejecutar localmente, no como rutina ciega. [Antifallo](rutina-antifallo-inicial.md).
- **Z abre, A/S falta:** comprobar UNC y membresía; reseleccionar grupo en targeting con Check Names, gpupdate y nueva sesión.
- **PC no llega a otra PC pero sí al server:** el servidor no vuelve compartidos todos los clientes. Comprobar servicio/firewall/recurso de la PC destino. Abrir445 no implica permisos y ping fallido no implica SMB caído.
- **Error al unir por contraseña pendiente:** usar cuenta autorizada para unión y completar cambio inicial con flujo de inicio de sesión; no convertir usuario común en administrador del dominio.

No resetear routers, recrear bosque, borrar AVHDX ni apagar firewall global como solución rápida.

## 16. Ensayo final y criterios de éxito

| Prueba | Resultado esperado |
|---|---|
| DHCP ADM y SOP | Pool/máscara/gateway/DNS correctos, servidor .10 |
| AD | Login cuenta común y OU/membresía correctas |
| DNS + web | Resolver intranet y HTTP200 desde ambos sectores |
| SMB | Crear/leer/editar/borrar propio y Comun; rechazo sector ajeno |
| GPO | A/Z o S/Z según grupo; gpresult usuario/equipo y bloqueo300s comprobado |
| Móviles | IP del sector, web, SMB autorizado, imagen visible en PC |
| Routing PT | C .0/26 y C .64/26, interfaces up/up, helper en G0/1 |
| Simulación | MAC cambia en router, IP se conserva sin NAT, TTL baja |
| Respaldo | Exportación completa fuera de origen y recuperación aislada documentada |

Ensayar crear un usuario/grupo nuevo y una carpeta Demo con sus ACL, configurar interfaces del router sin copiar ciegamente, explicar ARP/DHCP relay y distinguir Share/NTFS. Revertir solo cambios de ensayo identificados.

Para cada evidencia guardar fecha, equipo genérico, cuenta genérica, acción, resultado y captura sin clave. Usar [plantilla](../plantillas/resultado.md) y [criterios de consigna](requisitos.md). No inventar evidencias de pruebas no ejecutadas.

## Fuentes y límites de reproducción

[Fuentes oficiales](fuentes.md), [consigna original](../consigna/TFI-Redes-2026.pdf), [registros de pruebas](../evidencias/README.md) y [cierre actualizado](../sesiones/2026-12-03-guia-integral.md).

Esta guía describe un laboratorio académico sin Internet, con roles concentrados en un DC, HTTP sin TLS y concesiones de firmware. No es una arquitectura de producción. Aprobar con8 es un resultado informado por el autor, no certificación de seguridad ni de restauración. Los detalles que no tienen evidencia completa siguen señalados en el estado.
