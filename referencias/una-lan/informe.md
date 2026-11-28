# 1 Presentación del proyecto
## Resumen ejecutivo
Proponemos una infraestructura para TecnoSoporte, una pequeña organización dedicada al soporte informático. El escenario comprende dos áreas funcionales, Administración y Soporte Técnico, que necesitan trabajar con documentos compartidos, autenticación centralizada y acceso desde equipos cableados y dispositivos móviles. La solución utiliza una única LAN IPv4, un switch y dos routers domésticos configurados como puntos de acceso.
El servidor SRV 01 se ejecutará como máquina virtual y concentrará Active Directory, DNS, DHCP, recursos compartidos e intranet web. Los permisos se asignarán mediante grupos de seguridad del dominio. La separación entre áreas será organizativa y de autorización sobre los recursos; no se plantea aislamiento por VLAN ni filtrado entre subredes.
La elección permite aprovechar el equipamiento disponible y demostrar los servicios exigidos sin depender de un router principal con soporte 802.1Q. El funcionamiento interno no requiere Internet ni puerta de enlace. Esta decisión reduce la complejidad del montaje, pero limita el aislamiento frente a equipos comprometidos.
## Alcance y estado de la resolución
Este informe desarrolla el diseño, los parámetros de configuración, la secuencia de implementación y los criterios de aceptación. Las verificaciones de la variante física elegida se registran como pendientes hasta ejecutarlas sobre el montaje. Los diagramas son diseños del proyecto y no capturas de una implementación terminada.
La propuesta de una sola subred aplica subnetting mediante una máscara /27. Como la consigna solicita documentar la segmentación propuesta, corresponde validar con la docente que la separación funcional y por permisos sea suficiente. Si se exige segmentación de red entre áreas, será necesario incorporar interfaces de enrutamiento o un switch con VLAN y revisar esta arquitectura.
## Identificación del trabajo
| Campo | Definición |
| Asignatura | Redes de Datos y Redes de Información |
| Trabajo | Trabajo Final Integrador 2026 |
| Organización simulada | TecnoSoporte |
| Integrantes | Celina, Dylan, Gabriel, Nacho y Ramiro |
| Arquitectura | Una LAN y dos routers como AP |
| Documento | Resolución técnica y plan de implementación |

# 2 Escenario y requerimientos
## Funcionamiento de la organización
Administración gestiona documentación de clientes, presupuestos y seguimiento de servicios. Soporte Técnico registra incidencias, procedimientos y documentación de resolución. Ambas áreas comparten una carpeta común y una intranet que ofrece instrucciones de acceso y contactos internos.
El laboratorio representa cada área con una computadora cableada y un teléfono conectado por Wi Fi. La PC anfitriona del servidor se ubica en la mesa central y se conecta al switch. No se incorporan invitados ni equipos ajenos a la demostración.
## Objetivos verificables
| Objetivo | Criterio de aceptación |
| Conectividad integrada | Las dos PC y ambos móviles alcanzan los servicios internos |
| Administración centralizada | Al menos una PC se une al dominio y autentica usuarios |
| Direccionamiento automático | DHCP entrega dirección /27 y DNS de SRV 01 |
| Autorización por área | Cada grupo modifica su carpeta y no accede a la otra |
| Acceso móvil | Dos móviles abren un recurso SMB con credenciales válidas |
| Servicio adicional | La intranet responde por nombre y por dirección IP |
| Seguridad y monitoreo | Se documentan GPO, eventos y capturas de protocolos |
## Límites de la demostración
La red no se diseña para producción ni para disponibilidad continua. Un único servidor y un único switch constituyen puntos únicos de falla. No se incluyen redundancia, equipamiento de rack, UPS ni acceso remoto desde Internet. El servicio web será informativo y no transportará contraseñas ni datos sensibles.
Se utilizarán cuentas y archivos de demostración. La configuración de seguridad debe permitir las pruebas de manera controlada, sin desactivar globalmente los firewalls. La carpeta de Administración no se considerará una barrera de red: su protección depende de la autenticación y de las ACL del servidor.

# 3 Arquitectura lógica elegida
## Topología y roles
!FIG topologia | Figura 1 Topología lógica de una sola LAN
El switch une el servidor físico anfitrión con los dos AP. Cada computadora de área se conecta a un puerto LAN de su router reutilizado, cuyo switch interno prolonga la conectividad cableada. Los teléfonos se asocian al AP correspondiente. Este montaje requiere routers con puertos LAN libres y puente efectivo entre Ethernet y Wi Fi.
Todos los dispositivos usan 192.168.50.0/27. Los dos SSID identifican áreas y puntos de acceso, pero no crean por sí mismos redes aisladas. Un equipo de Administración puede alcanzar la dirección de otro de Soporte; el servidor decide qué archivos puede abrir cada identidad.
## Funciones que se eliminan
No se configuran troncales, etiquetas 802.1Q, subinterfaces, enrutamiento entre VLAN ni relay DHCP. Los routers funcionan como AP y no deben introducir una segunda traducción NAT o un segundo servidor DHCP. Los puertos WAN permanecen sin utilizar en la conversión manual LAN a LAN.
Si un equipo dispone de un modo AP nativo que reutiliza WAN como enlace ascendente, se seguirá su manual específico y se documentará ese cambio de puerto. El criterio de aceptación es que los clientes reciban DHCP directamente de SRV 01 y puedan comunicarse con toda la LAN autorizada.

# 4 Plano físico y montaje
## Distribución propuesta
!FIG plano | Figura 2 Plano esquemático del laboratorio
El plano representa tres sectores funcionales sobre mesas: Administración, infraestructura central y Soporte. No describe un edificio relevado ni fija distancias arquitectónicas. Las longitudes de cable se estiman para una demostración compacta y deben comprobarse antes de comprar.
La mesa central reúne switch, PC anfitriona y alimentación. Cada AP se ubica cerca de sus clientes, con espacio para ventilación y sin cubrirlo con objetos metálicos. El tendido se realizará por los bordes de las mesas para reducir tirones y cruces de paso.
## Secuencia de armado
1. Etiquetar los cinco cables y los extremos según la tabla de conexiones.
2. Preparar cada AP de manera aislada y asignarle su IP de administración antes de unirlo al switch.
3. Conectar HOST 01 y ambos AP al switch, y las PC a los puertos LAN de sus AP.
4. Encender switch y AP; iniciar SRV 01 y comprobar sus servicios antes de renovar los clientes.
5. Asociar los móviles, comprobar concesiones DHCP y ejecutar las pruebas de acceso.
Un router configurado con DHCP activo se conectará solamente después de desactivar ese servicio. Esto evita que los clientes reciban configuraciones diferentes de forma aleatoria. Se emplearán fuentes compatibles con cada equipo, sin intercambiarlas por semejanza del conector.

# 5 Equipamiento y materiales
## Lista mínima para el montaje
| Elemento | Cantidad | Características necesarias |
| Switch | 1 | Al menos 5 puertos RJ45; administrable o común |
| Router para AP Administración | 1 | Puertos LAN, Wi Fi, WPA2 AES y DHCP desactivable |
| Router para AP Soporte | 1 | Las mismas funciones; no requiere VLAN |
| PC anfitriona | 1 | Virtualización habilitada, Ethernet y espacio para SRV 01 |
| PC cliente Administración | 1 | Windows Pro, Education o Enterprise para unir al dominio |
| PC cliente Soporte | 1 | Ethernet; preferentemente edición de Windows apta para dominio |
| Teléfono Administración | 1 | Wi Fi y aplicación compatible con SMB 2 o SMB 3 |
| Teléfono Soporte | 1 | Wi Fi y aplicación compatible con SMB 2 o SMB 3 |
| Cables UTP de 3 m | 4 | Cat 5e o Cat 6, directos, RJ45 macho a macho, armados |
| Cable UTP de 1 m | 1 | Cat 5e o Cat 6, directo, RJ45 macho a macho, armado |
| Adaptador USB a Ethernet para PC ADM | 1 si falta RJ45 | Compatible con el sistema operativo de esa PC |
| Adaptador USB a Ethernet para PC SOP | 1 si falta RJ45 | Segundo adaptador independiente |
| Fuente del switch | 1 | Según tensión, corriente mínima y polaridad de su etiqueta |
| Fuente del AP Administración | 1 | Específica y compatible con el equipo elegido |
| Fuente del AP Soporte | 1 | Específica y compatible con el equipo elegido |
| Cargador de HOST 01 | 1 si corresponde | Para el equipo anfitrión |
| Cargador de PC ADM | 1 si corresponde | Para el cliente Administración |
| Cargador de PC SOP | 1 si corresponde | Para el cliente Soporte |
| Zapatilla eléctrica | Según tomas | En buen estado y dimensionada para el montaje |
Los adaptadores no son necesarios si las PC ya tienen Ethernet. Los cargadores se requieren si los equipos son portátiles. Cat 5e alcanza para este laboratorio; no es obligatorio comprar Cat 6. Un cable marcado Cat 5 puede reutilizarse si negocia el enlace previsto y supera las pruebas, aunque se priorizarán los Cat 5e disponibles. No se requieren conectores sueltos, crimpadora ni patch panel al comprar cables terminados.

# 6 Cableado y puertos
## Plan de conexiones
| Cable | Origen | Destino | Longitud |
| C01 | SW 01 puerto 1 | AP ADM LAN 1 | 3 m |
| C02 | SW 01 puerto 2 | AP SOP LAN 1 | 3 m |
| C03 | SW 01 puerto 3 | HOST 01 Ethernet | 1 m |
| C04 | AP ADM LAN 2 | PC ADM Ethernet | 3 m |
| C05 | AP SOP LAN 2 | PC SOP Ethernet | 3 m |
La cantidad base es de cinco cables y trece metros en total. Es una estimación de compra por tramos, no una medición de recorrido. Un sexto cable terminado puede llevarse como repuesto opcional. No se necesita el antiguo cable entre router principal y switch porque ese router se elimina.
## Compatibilidad de los enlaces
Los cables directos sirven para los enlaces PC a LAN y HOST 01 a switch. Para los enlaces switch a LAN del AP, comprobar soporte Auto MDI X en al menos un extremo. Si ambos equipos son antiguos y no lo admiten, el enlace entre switches puede necesitar cable cruzado. La decisión se confirma con los modelos y una prueba real de enlace antes de la exposición.
Si un AP tiene un único puerto o no puentea sus puertos LAN como se espera, conectar su PC directamente a SW 01. En ese montaje el switch necesita cinco puertos ocupados y deben ajustarse los destinos y las longitudes de C04 y C05; la cantidad de cables sigue siendo cinco.
## Identificación y verificación
Se colocarán etiquetas C01 a C05 en ambos extremos. Verificar indicadores de enlace, velocidad negociada y estabilidad. Si se observan cortes o errores, sustituir primero el tramo sospechoso y luego cambiar de puerto. No se considerará el color del cable como evidencia de su categoría ni de su pinout.

# 7 Direccionamiento IPv4 y subnetting
## Cálculo de la subred
Se toma el bloque privado 192.168.50.0/24 como espacio de planificación y se utiliza su primera subred /27 para el laboratorio. Una máscara /27 deja cinco bits para hosts: 2 elevado a 5 equivale a 32 direcciones, de las cuales 30 son utilizables. El salto entre subredes es 32 en el último octeto.
| Parámetro | Valor |
| Subred utilizada | 192.168.50.0/27 |
| Máscara decimal | 255.255.255.224 |
| Máscara binaria | 11111111.11111111.11111111.11100000 |
| Dirección de red | 192.168.50.0 |
| Hosts utilizables | 192.168.50.1 a 192.168.50.30 |
| Broadcast | 192.168.50.31 |
| Próxima subred disponible | 192.168.50.32/27; no implementada |
El montaje base contiene ocho interfaces IP relevantes: servidor virtual, anfitrión, dos AP, dos PC y dos móviles. El switch no administrable no requiere dirección. Si se utiliza un switch administrable, puede asignarse 192.168.50.4 como dirección de gestión y registrarse como un noveno host.
La capacidad de 30 hosts deja margen para concesiones de prueba y dispositivos adicionales sin sobredimensionar la LAN. Que el bloque de planificación permita ocho subredes /27 no significa que esas ocho subredes estén desplegadas. En esta variante se utiliza solamente una.
## Gateway y DNS
La LAN aislada no tiene puerta de enlace. No se asignará la IP de un AP como gateway ni como DNS. Todos los clientes del dominio consultarán 192.168.50.10 como DNS. Un DNS público configurado directamente en esos clientes no resuelve las zonas y registros internos del dominio.

# 8 Plan de direcciones y DHCP
!FIG direcciones | Figura 3 Distribución de las direcciones de la LAN
## Direcciones estables y rango dinámico
| Dispositivo o uso | Dirección | Asignación |
| AP ADM | 192.168.50.2 | Estática fuera del pool |
| AP SOP | 192.168.50.3 | Estática fuera del pool |
| SRV 01 | 192.168.50.10 | Estática fuera del pool |
| HOST 01 | 192.168.50.11 | Estática fuera del pool |
| PC y móviles | 192.168.50.20 a .29 | DHCP; diez concesiones |
| Futuro gateway | 192.168.50.1 | Reservada; no activa |
| Crecimiento y gestión | Restantes hosts útiles | Sin asignar; fuera del pool |
La representación gráfica distingue dirección fija, espacio reservado y pool DHCP; no indica dispositivos ya encendidos. Las direcciones recibidas por las PC y los móviles pueden variar. Se registrará la concesión real junto con la MAC utilizada, sin presentar .20 o .21 como resultados observados.
El ámbito LAN TFI usará máscara /27, DNS 192.168.50.10 y sufijo tecno.test. No se publicará la opción 003 Router mientras no exista gateway. Las direcciones críticas quedan reservadas operativamente al estar fuera del rango dinámico. Si se configura una reserva DHCP para un cliente, se usará su identificador real y se mantendrá dentro del ámbito.

# 9 Configuración de los dos puntos de acceso
## Parámetros comunes
| Parámetro | AP Administración | AP Soporte |
| Nombre de equipo | AP ADM | AP SOP |
| IP de gestión | 192.168.50.2/27 | 192.168.50.3/27 |
| SSID | TFI Administracion | TFI Soporte |
| Modo | AP o puente LAN a Wi Fi | AP o puente LAN a Wi Fi |
| DHCP propio | Desactivado | Desactivado |
| Seguridad | WPA2 Personal con AES | WPA2 Personal con AES |
| Canal inicial en 2.4 GHz | 1 | 11 |
| Ancho inicial | 20 MHz | 20 MHz |
| Uplink manual | LAN 1 hacia SW 01 | LAN 1 hacia SW 01 |
## Procedimiento para cada equipo
1. Conectar una PC por cable al equipo aislado y acceder a su interfaz de administración usando los datos del modelo.
2. Guardar la configuración previa si el equipo es prestado. No restablecer un equipo que siga prestando servicio al proveedor o a una vivienda sin autorización.
3. Configurar modo AP si está disponible. En conversión manual, cambiar la dirección LAN, aplicar la máscara /27 y desactivar el servidor DHCP.
4. Configurar SSID, WPA2 AES y una contraseña de al menos doce caracteres. Registrar la contraseña en un medio privado, fuera del informe.
5. Desactivar WPS, administración remota desde WAN y aislamiento de clientes si este impide el acceso del móvil al servidor.
6. Reconectar por la nueva IP de gestión, guardar y reiniciar. Conectar el uplink LAN al switch y verificar que la configuración persista.
Los canales 1 y 11 son un punto de partida; deben ajustarse según ocupación e interferencia del lugar. No se habilitará una red de invitados que bloquee los recursos internos. El modo puente de un módem DSL u ONT no debe confundirse con usar su Wi Fi como AP de la LAN: se debe verificar qué interfaces une realmente cada opción del firmware.

# 10 Virtualización y recursos del servidor
!FIG virtualizacion | Figura 4 Conexión del servidor virtual con los equipos físicos
## Dimensionamiento inicial
La plataforma propuesta es Hyper V sobre Windows 11 Pro. SRV 01 se creará como VM de generación 2, con dos procesadores virtuales, 4 GB de RAM iniciales y disco virtual de 80 GB de expansión dinámica. Si la carga lo requiere y el anfitrión tiene memoria libre, se aumentará a 6 GB. No se dependerá del archivo de paginación como reemplazo de RAM física.
El directorio propuesto es D:\TFI-Redes\SRV-01. El disco dinámico crecerá con el uso real y no debe confundirse su capacidad máxima con espacio libre garantizado. Antes de instalar, comprobar espacio disponible, conservar margen libre y limitar checkpoints prolongados. La VM utilizará Windows Server 2025 Standard con experiencia de escritorio y una licencia o evaluación válida.
## Red virtual
Crear el conmutador externo TFI LAN asociado al adaptador Ethernet físico conectado a SW 01. Permitir que el sistema anfitrión comparta ese adaptador y conectar la única NIC de SRV 01 a ese conmutador. No habilitar identificación de VLAN. El Default Switch con NAT no se utilizará como red de la demostración.
La IP 192.168.50.11 corresponde a la interfaz vEthernet del anfitrión cuando este comparte el conmutador; 192.168.50.10 se configura dentro de la VM. Evitar asignar ambas direcciones al mismo sistema. El servidor virtual y los clientes físicos deben quedar en el mismo dominio de broadcast [2].

# 11 Preparación de Windows Server
## Instalación y configuración base
1. Instalar Windows Server con experiencia de escritorio y establecer la contraseña local de administración sin publicarla.
2. Renombrar el servidor a SRV-01. Reiniciar antes de instalar el dominio.
3. Configurar su NIC con 192.168.50.10, máscara 255.255.255.224, sin gateway y DNS preferido 192.168.50.10.
4. Ajustar zona horaria, fecha y hora; mantener el reloj de los clientes coherente con el servidor para la autenticación.
5. Instalar los roles AD DS y DNS, promover a un nuevo bosque tecno.test y usar TECNO como nombre NetBIOS.
6. Definir la contraseña DSRM en forma privada y conservarla fuera de las capturas. Reiniciar y comprobar que Active Directory y DNS respondan.
La promoción se realiza desde Administrador del servidor y el asistente de AD DS [3]. En este laboratorio se utiliza un dominio reservado para pruebas, sin pretender registrar un nombre público. La cuenta administrativa se reserva para tareas de instalación; los cinco usuarios del trabajo no pertenecerán a Domain Admins.
## Comprobaciones antes de continuar
Ejecutar ipconfig /all para confirmar nombre, dirección y DNS. Abrir Usuarios y equipos de Active Directory y verificar el dominio. En DNS debe existir la zona directa tecno.test con registros del controlador y los registros SRV de localización del dominio.
Crear una zona inversa 192.168.50 y el PTR del servidor para facilitar diagnósticos. Si el asistente crea una zona /24, ello organiza las consultas inversas y no cambia la máscara /27 de las interfaces. Verificar el servicio DNS antes de unir clientes o de configurar accesos por nombre.
## Concentración de roles
AD DS, DNS, DHCP, SMB e IIS se concentran en una sola VM para reducir recursos en el laboratorio. Esta concentración facilita la demostración, pero aumenta el impacto de una falla y la superficie de ataque del controlador. En una implementación productiva se separarían funciones y se incorporarían respaldo y redundancia.

# 12 Active Directory y organización de usuarios
!FIG dominio | Figura 5 Estructura propuesta del dominio
## Unidades organizativas
Crear TFI2026 como OU principal y, dentro de ella, Usuarios, Grupos y Equipos. Los cinco usuarios y los dos grupos se ubicarán en sus OU correspondientes. Las computadoras cliente se moverán a Equipos después de unirlas al dominio. SRV 01 permanecerá en Domain Controllers y no se moverá a la OU de clientes.
## Cuentas y pertenencia
| Usuario | Inicio de sesión | Grupo de seguridad |
| Celina | celina@tecno.test | GG_Administracion |
| Dylan | dylan@tecno.test | GG_Soporte |
| Gabriel | gabriel@tecno.test | GG_Administracion |
| Nacho | nacho@tecno.test | GG_Soporte |
| Ramiro | ramiro@tecno.test | GG_Soporte |
La distribución constituye una asignación funcional del escenario y puede ajustarse antes de implementar. Los dos grupos serán globales y de seguridad. Cada usuario tendrá contraseña propia, sin privilegios administrativos, y deberá cambiar la contraseña temporal en el primer inicio de sesión. Ese cambio se realizará desde un cliente Windows antes de probar SMB en el móvil, porque muchas aplicaciones no permiten cambiar contraseñas vencidas.

# 13 Recursos compartidos y permisos
## Estructura de archivos
Crear C:\TFI\Administracion, C:\TFI\Soporte y C:\TFI\Comun. Publicarlas respectivamente como Administracion, Soporte y Comun. Guardar archivos de demostración identificables en cada carpeta. El acceso de red utilizará rutas como \\SRV-01\Administracion.
| Grupo | Administracion | Soporte | Comun |
| GG_Administracion | Modificar | Sin acceso | Modificar |
| GG_Soporte | Sin acceso | Modificar | Modificar |
| Administradores | Control total | Control total | Control total |
| SYSTEM | Control total NTFS | Control total NTFS | Control total NTFS |
## Aplicación de permisos
En cada carpeta privada, deshabilitar la herencia NTFS y revisar las entradas heredadas antes de retirarlas. Conservar Administradores y SYSTEM con control total. Otorgar Modificar únicamente al grupo del área, aplicado a carpeta, subcarpetas y archivos. En Comun otorgar Modificar a ambos grupos.
En permisos del recurso compartido otorgar Cambiar al grupo correspondiente y Control total a Administradores. Retirar concesiones amplias que habiliten acceso a todos. Los permisos efectivos por red son la combinación más restrictiva entre permisos del recurso compartido y NTFS; configurar uno no reemplaza al otro.
No se requiere una entrada Denegar para el grupo contrario: la ausencia de permiso es suficiente si no existen otras concesiones heredadas. Las denegaciones explícitas pueden complicar la administración cuando una persona pertenece a varios grupos.
## Pruebas y sesiones de acceso
Con Celina, crear y modificar un archivo en Administracion y comprobar rechazo al abrir Soporte. Repetir con Dylan en sentido inverso. Ambos deben crear archivos en Comun. Al cambiar de identidad, cerrar conexiones y credenciales guardadas del servidor: Windows puede reutilizar una sesión SMB existente y falsear la prueba.
El acceso por IP sirve para diagnosticar DNS, pero la demostración normal utilizará el nombre del servidor. Un acceso exitoso con la cuenta administrativa no demuestra que los permisos de los usuarios sean correctos.

# 14 DHCP y DNS
## Configuración del ámbito
Instalar DHCP Server, completar su configuración posterior y autorizarlo en Active Directory. Crear y activar el ámbito LAN TFI, desde 192.168.50.20 hasta 192.168.50.29, máscara 255.255.255.224 y concesión inicial de ocho horas. Configurar opción 006 DNS con 192.168.50.10 y opción 015 con tecno.test. Omitir opción 003 porque no hay router de salida [4].
!FIG dhcp | Figura 6 Intercambio básico de DHCP en la misma LAN
## Resolución de nombres
DNS contiene los registros del dominio y el registro A de SRV-01. Crear además intranet.tecno.test apuntando a 192.168.50.10. Los clientes deben poder resolver el servidor, la intranet y los registros SRV del dominio. Las consultas pueden utilizar UDP o TCP 53 según el intercambio.
No se necesitan reenviadores públicos para el funcionamiento local. Si se incorporan después, requieren una salida real y no sustituyen la configuración de DNS del dominio en los clientes. Para comprobar DHCP, renovar una PC y observar su concesión en la consola del servidor; no basta con que tenga una dirección configurada manualmente.

# 15 Clientes Windows y acceso móvil
## Incorporación de las computadoras
PC ADM y PC SOP utilizarán DHCP. Como nombres de equipo se propone PC-ADM y PC-SOP. Comprobar con ipconfig /all que la máscara sea /27, el DNS sea .10 y no haya una puerta de enlace ajena. Windows Home no permite la unión clásica a Active Directory; se requiere una edición compatible o un cliente virtual con dicha edición.
Desde las propiedades de sistema, unir al dominio tecno.test con credenciales autorizadas y reiniciar. Luego iniciar sesión como TECNO\celina o TECNO\dylan, confirmar la identidad y mover el objeto del equipo a OU Equipos. La consigna exige al menos un cliente de dominio; el diseño propone ambos para demostrar las dos áreas.
## Integración de los teléfonos
1. Asociar el primer teléfono a TFI Administracion y el segundo a TFI Soporte.
2. Verificar IP, máscara y DNS recibidos. Mantener la misma MAC privada durante la prueba o registrar que el sistema la cambia.
3. En una aplicación de archivos compatible con SMB 2 o SMB 3, agregar SRV-01.tecno.test o 192.168.50.10 como servidor.
4. Especificar TECNO como dominio y la cuenta del área. Probar lectura, carga y edición según las funciones de la aplicación.
5. Intentar abrir la carpeta del área contraria y registrar el rechazo. No guardar capturas con contraseñas visibles.
Los móviles acceden con credenciales del dominio a SMB; no se afirma que estén unidos a Active Directory como una PC Windows. Si la aplicación no resuelve nombres locales, probar primero por IP y corregir su DNS o método de resolución.
## Diagnóstico de conectividad inalámbrica
Un teléfono puede mostrar Wi Fi conectado y advertir que no hay Internet; eso es esperable en la LAN aislada. Durante las pruebas puede desactivarse temporalmente el uso de datos móviles para evitar rutas externas. Si recibe DHCP pero no alcanza el servidor, revisar aislamiento de clientes, red de invitados y firewall antes de cambiar el esquema IP.

# 16 Políticas de grupo y seguridad de cuentas
## Políticas sobre las PC cliente
Crear GPO TFI Equipos y vincularla a la OU Equipos. Establecer bloqueo por inactividad de 300 segundos mediante Inicio de sesión interactivo Límite de inactividad del equipo, habilitar el firewall en el perfil de dominio y mantener las reglas necesarias para los servicios. Las reglas ICMP de prueba se limitarán a la subred del laboratorio.
Para la configuración de usuario se propone GPO TFI Usuarios vinculada a OU Usuarios, con bloqueo protegido por contraseña y una unidad común hacia \\SRV-01\Comun. Las unidades privadas se pueden mapear mediante preferencias de directiva con orientación al grupo de seguridad. El mapeo facilita el acceso, pero no constituye una autorización: la protección real permanece en las ACL.
## Contraseñas y bloqueo
La política de contraseñas de cuentas del dominio se configura en el nivel del dominio, mediante la directiva de cuentas correspondiente; no basta con vincular una GPO a la OU Usuarios [5]. Se propone longitud mínima de doce caracteres, complejidad habilitada e historial de cinco contraseñas. Son parámetros del laboratorio y deben documentarse junto con las decisiones de operación.
Configurar bloqueo tras cinco intentos fallidos, duración de quince minutos y reinicio del contador tras quince minutos. Probar el bloqueo únicamente con una cuenta de demostración y conservar otra cuenta administrativa disponible para recuperación. Evitar repetir intentos que bloqueen accidentalmente la cuenta usada en la exposición.
## Verificación de aplicación
Ejecutar gpupdate /force en el cliente y revisar gpresult /r o un informe HTML generado con gpresult /h. Confirmar que las GPO esperadas figuren como aplicadas y que el equipo esté en la OU correcta. Algunas configuraciones exigen cerrar sesión o reiniciar.
Para comprobar el bloqueo de pantalla, esperar el intervalo establecido y volver a autenticarse. Para las unidades, verificar la ruta y la identidad que abrió la sesión. Documentar cambios de GPO, ámbito, filtros y resultado, sin asumir que un vínculo creado implica aplicación correcta.

# 17 Intranet web como servicio adicional
## Servicio elegido
Se implementará IIS en SRV 01 para publicar una intranet informativa accesible desde las PC y los móviles. El contenido incluirá el nombre de la organización, las dos áreas, instrucciones para abrir recursos compartidos y recomendaciones para solicitar asistencia. Será contenido estático y no tendrá formularios de autenticación ni datos personales sensibles.
Instalar Web Server IIS con contenido estático y consola de administración. Crear un directorio C:\TFI\Intranet y un sitio TFI Intranet en TCP 80. Si Default Web Site ya ocupa el mismo enlace, detenerlo o modificar sus bindings antes de habilitar el sitio nuevo.
## DNS y permisos del sitio
Crear el registro A intranet.tecno.test con IP 192.168.50.10. El sitio puede usar un binding sin nombre de host, limitado al laboratorio, para admitir tanto http://intranet.tecno.test como http://192.168.50.10. Asignar lectura a la identidad que utilice IIS sobre los archivos del sitio; los usuarios comunes no deben modificar ese contenido mediante la carpeta Comun.
Permitir TCP 80 desde 192.168.50.0/27 en el firewall y comprobar el sitio localmente antes de probar desde otra PC. Si por IP responde y por nombre falla, revisar DNS. Si el nombre resuelve pero la conexión se rechaza, revisar el servicio, binding y firewall.
## Alcance de HTTP
HTTP se utiliza para observar el servicio y el intercambio TCP en Wireshark. El contenido viaja sin cifrar; por ello no se publicarán contraseñas ni información confidencial. HTTPS con un certificado confiable para los clientes se propone como mejora. El acceso a carpetas seguirá realizándose mediante SMB autenticado, no mediante enlaces que incluyan credenciales.
Como evidencia se conservarán una captura de la página desde una PC, otra desde un móvil y el registro de una solicitud en IIS. Un gráfico de disponibilidad solo se incorporará cuando exista una medición real.

# 18 Monitoreo y captura de tráfico
## Herramientas y objetivos
Se utilizarán Wireshark para observar protocolos, Monitor de rendimiento para carga y actividad, y Visor de eventos para autenticación, errores y servicios. En conjunto permiten analizar tráfico, disponibilidad y eventos sin instalar una plataforma pesada adicional en el controlador de dominio.
En un switch común, Wireshark no ve automáticamente todos los unicast de los demás puertos. Para estudiar SMB y HTTP se capturará en la PC que genera el tráfico; para tráfico del servidor se capturará en SRV 01 con el adaptador correcto. Los broadcasts DHCP y ARP tienen un alcance distinto del tráfico unicast. No se presentará una captura parcial como visibilidad completa de toda la LAN.
## Capturas previstas
| Intercambio | Acción para generarlo | Filtro de visualización |
| DHCP | Liberar y renovar una PC cliente | udp.port == 67 or udp.port == 68 |
| Resolución de nombres | Consultar intranet.tecno.test | dns |
| Descubrimiento local | Contactar un host tras vaciar caché ARP de prueba | arp |
| Conectividad | Ejecutar ping hacia SRV 01 | icmp |
| Intranet | Abrir la página desde el cliente capturado | tcp.port == 80 |
| Archivos | Abrir y copiar un archivo del área | tcp.port == 445 |
El filtro DHCP selecciona datagramas de los puertos de servidor y cliente. La caché ARP solo se modificará si es necesario para generar el intercambio y desde una consola autorizada del equipo de prueba.
## Disponibilidad y eventos
Tomar diez muestras consecutivas de ping a intervalos definidos, registrar fecha, equipo y pérdida observada. En Monitor de rendimiento agregar uso de CPU, memoria disponible y bytes por segundo de la interfaz del servidor durante una copia de archivo. Revisar eventos de DNS, DHCP y Sistema; para accesos, habilitar auditoría de inicio de sesión y revisar 4624 y 4625 según corresponda.
Los eventos de acceso detallado a archivos requieren además la política de auditoría y SACL sobre el recurso. Una captura o una gráfica se interpretará indicando dónde se midió, durante cuánto tiempo y qué limitaciones tiene el dato.

# 19 Aplicación del modelo TCP IP
## Relación entre capas y componentes
| Capa TCP IP | Elementos del proyecto | Aplicación práctica |
| Aplicación | DNS, DHCP, Kerberos, LDAP, SMB y HTTP | Nombres, configuración, identidad, archivos e intranet |
| Transporte | TCP y UDP | Sesiones confiables y datagramas según el protocolo |
| Internet | IPv4 e ICMP | Direccionamiento de hosts y diagnóstico de conectividad |
| Acceso a red | Ethernet, Wi Fi y ARP | Entrega local y asociación entre IP y MAC |
En este diseño, un cliente determina con su máscara que 192.168.50.10 es un destino local. Usa ARP para obtener la MAC correspondiente y envía tramas a través de su enlace Ethernet o Wi Fi. El switch reenvía según su tabla MAC y el AP puentea entre el medio inalámbrico y Ethernet. No se atraviesa un router para alcanzar SRV 01.
## Ejemplo con la intranet
Al escribir http://intranet.tecno.test, el cliente consulta DNS, obtiene 192.168.50.10 y abre una conexión TCP hacia el puerto 80. El establecimiento incluye SYN, SYN ACK y ACK. Luego solicita la página HTTP y recibe su contenido. Si se prueba por IP y funciona, pero por nombre no, la capa física puede estar correcta y el problema encontrarse en DNS.
## TCP y UDP en el laboratorio
TCP ofrece entrega ordenada, confirmaciones y retransmisiones. Se observará en SMB sobre TCP 445 y en HTTP sobre TCP 80. UDP no incorpora esas garantías de transporte; se utilizará en DHCP y en muchas consultas DNS. Una aplicación puede implementar sus propios controles sobre UDP, y DNS también puede utilizar TCP.
Un ping utiliza ICMP, no TCP ni UDP. Por ello, ping exitoso no demuestra que SMB o HTTP estén disponibles. Tampoco un ping bloqueado prueba por sí solo una falla de enlace: puede existir una regla de firewall que permita el servicio y rechace ICMP.

# 20 Seguridad y limitaciones de la LAN
## Riesgos y controles
| Riesgo | Control del laboratorio | Limitación o mejora |
| DHCP no autorizado | Desactivar DHCP de los dos AP | Un switch común no ofrece DHCP snooping |
| Acceso indebido a archivos | Grupos, NTFS y permisos SMB | Revisar herencias y credenciales reutilizadas |
| Compromiso de un cliente | Firewall, usuarios sin privilegios y parches | La LAN no impide movimiento lateral por subred |
| Acceso Wi Fi ajeno | WPA2 AES, claves privadas y WPS desactivado | No se implementa 802.1X |
| Caída del servidor | Copia de configuración y respaldo de datos | No hay un segundo controlador de dominio |
| Servicio web expuesto | Solo contenido estático y alcance LAN | Migrar a HTTPS y separar roles en producción |
| Pérdida de configuraciones | Exportaciones, inventario y copias externas | Un checkpoint no sustituye un respaldo |
## Alcance real de la separación
Dos nombres de Wi Fi distintos no constituyen dos redes independientes. Los clientes comparten broadcasts y pueden intentar contactar otros hosts. Los permisos SMB protegen recursos del servidor, pero no aíslan las PC entre sí. Esta distinción debe sostenerse tanto en los diagramas como en la defensa oral.
Se mantendrá activo el firewall y se habilitarán reglas específicas para los servicios requeridos. No se expondrán SMB, LDAP o la administración del controlador hacia Internet. Las cuentas de prueba no utilizarán contraseñas personales que los integrantes empleen en otros servicios.
## Evolución del diseño
Una mejora posterior puede incorporar un switch administrable y un router físico o virtual con tres interfaces lógicas, recuperando VLAN por área e infraestructura. Otra alternativa consiste en separar las subredes mediante interfaces físicas de pfSense. Ambas requieren rediseñar gateway, DHCP relay, rutas y reglas, y no forman parte del montaje plano aquí resuelto.

# 21 Adaptación de Cisco Packet Tracer
## Correspondencia con la implementación física
El archivo anterior mostraba tres VLAN y un router Cisco como puerta de enlace. Ese esquema no representa la variante seleccionada y debe actualizarse. El diagrama del informe corresponde a la nueva LAN; no constituye evidencia de que el archivo .pkt ya haya sido modificado.
## Procedimiento de actualización
1. Guardar una copia del archivo con un nombre que identifique la variante de una sola LAN.
2. Retirar el router principal y su enlace. Mantener un switch, dos routers inalámbricos, un servidor, dos PC y dos teléfonos.
3. Configurar todos los puertos utilizados del switch como acceso en la misma VLAN, por ejemplo VLAN 1. Retirar la configuración troncal del montaje anterior.
4. Conectar los routers inalámbricos por sus puertos LAN, asignar .2 y .3 con máscara /27 y desactivar DHCP en ambos.
5. Cambiar Server PT a 192.168.50.10/27, sin gateway, DNS .10. Eliminar o desactivar los ámbitos correspondientes a las redes anteriores.
6. Crear un único pool DHCP .20 a .29, máscara /27, DNS .10. Revisar que no quede activo un pool predeterminado con datos incompatibles.
7. Crear intranet.tecno.test en DNS, habilitar HTTP, renovar las PC y asociar los móviles a sus SSID.
8. Comprobar ping, DNS y HTTP entre todos los sectores y guardar la configuración y el archivo.
## Qué se demuestra en cada entorno
Packet Tracer permite representar la topología, el direccionamiento y servicios simplificados. No reemplaza Windows Server para demostrar Active Directory, permisos NTFS, GPO ni aplicaciones SMB reales de teléfonos. Esas evidencias deben producirse en la implementación física y virtual.
Los colores de los sectores señalarán funciones organizativas y no VLAN. No se conservarán rótulos VLAN 10, 20 o 30 sobre una LAN común. La documentación de puertos, direcciones y nombres deberá coincidir con la copia final del .pkt y con el montaje presentado.

# 22 Plan de implementación y responsabilidades
## Orden de trabajo
| Etapa | Actividad y salida verificable |
| 1 Preparación | Inventario, fuentes, cables y acceso a administración de AP |
| 2 Red | Dos AP en puente, switch y conectividad Ethernet estable |
| 3 Servidor | VM, dirección fija, nombre y dominio con DNS operativo |
| 4 Identidades | OU TFI2026, cinco usuarios y dos grupos |
| 5 Servicios | DHCP, recursos SMB y sitio IIS |
| 6 Clientes | Unión al dominio y asociación de los dos móviles |
| 7 Seguridad | ACL, GPO y pruebas positivas y negativas |
| 8 Evidencias | Capturas, registros, .pkt actualizado e informe final |
No se avanzará con clientes de dominio mientras DNS no responda correctamente. Las pruebas inalámbricas se realizarán después de verificar el servidor por cable, para distinguir una falla de servicios de una falla de asociación Wi Fi.
## Distribución propuesta de tareas
| Integrante | Responsabilidad propuesta | Evidencia a preparar |
| Celina | Usuarios y permisos de Administración | Acceso permitido y rechazado |
| Dylan | AP y conectividad inalámbrica | Dos asociaciones y parámetros Wi Fi |
| Gabriel | Windows Server, dominio y DNS | Configuración de VM y dominio |
| Nacho | Cableado, switch y Packet Tracer | Puertos, plano y .pkt actualizado |
| Ramiro | DHCP, monitoreo e intranet | Concesiones, capturas y página web |
La distribución es una propuesta de organización y no un registro de trabajo ya realizado. Todos deberán poder explicar el recorrido de una solicitud y los criterios de seguridad. Antes de la exposición, se guardarán configuraciones y archivos de evidencia en una carpeta de respaldo que no dependa únicamente de la VM.

# 23 Pruebas de aceptación
## Registro de validaciones
Los siguientes casos definen qué se considera correcto. Su estado inicial es pendiente; al ejecutarlos se añadirá fecha, equipo, identidad y evidencia. No se reemplazará el resultado real por la expectativa de diseño.
| ID | Prueba | Resultado esperado |
| T01 | Enlaces de C01 a C05 | Indicadores activos y conexión estable |
| T02 | DHCP en ambas PC | Dirección .20 a .29, /27 y DNS .10 |
| T03 | DHCP en ambos móviles | Concesiones del único servidor autorizado |
| T04 | Conectividad de cada host | Alcance a SRV 01 y a sus servicios |
| T05 | DNS del dominio | Resolución de SRV 01, intranet y registros SRV |
| T06 | Unión y acceso al dominio | Inicio de sesión con usuario de TFI2026 |
| T07 | Administración por SMB | Celina modifica Administracion y no abre Soporte |
| T08 | Soporte por SMB | Dylan modifica Soporte y no abre Administracion |
| T09 | Carpeta Comun | Ambos grupos leen, crean y modifican |
| T10 | SMB desde dos teléfonos | Acceso autenticado y rechazo según matriz |
| T11 | Directivas de grupo | GPO aplicada y bloqueo de pantalla comprobado |
| T12 | IIS desde PC y móvil | Página por IP y por nombre |
| T13 | Wireshark y monitoreo | Intercambios, eventos y contadores identificados |
| T14 | Reinicio controlado | AP conservan ajustes y servicios vuelven a operar |
## Pruebas de conectividad entre dispositivos
Desde cada PC comprobar la otra PC, ambos AP, HOST 01 y SRV 01, con ICMP cuando el destino lo admita. Desde los teléfonos comprobar acceso al servidor y a las direcciones de gestión autorizadas. Si un destino bloquea ping, registrar esa condición y verificar el servicio correspondiente sin desactivar toda la protección.
Para T14 reiniciar primero los AP y comprobar persistencia; luego reiniciar SRV 01 y repetir DNS, DHCP y SMB. No se declarará persistencia si solo se probó la configuración antes del reinicio. El cierre de la implementación exige que las validaciones obligatorias tengan evidencia real y que las incidencias restantes estén explicadas.

# 24 Evidencias y trazabilidad de la consigna
## Evidencias a conservar
| Evidencia | Contenido mínimo | Casos relacionados |
| E01 | Foto del montaje y etiquetas de puertos | T01 |
| E02 | Configuración LAN, Wi Fi y DHCP desactivado de ambos AP | T03 y T14 |
| E03 | VM y conmutador externo de Hyper V | T04 |
| E04 | ipconfig y concesiones de PC y móviles | T02 y T03 |
| E05 | Dominio, OU, usuarios, grupos y equipos | T05 y T06 |
| E06 | Permisos SMB y NTFS más pruebas con dos cuentas | T07 a T10 |
| E07 | Informe gpresult y bloqueo visible | T11 |
| E08 | Intranet en PC y móvil y registro de IIS | T12 |
| E09 | Archivos pcapng, eventos y contadores | T13 |
| E10 | Topología final .pkt y configuración posterior al reinicio | T14 |
Las capturas deberán mostrar la configuración pertinente y su contexto, sin contraseñas, claves Wi Fi ni datos personales innecesarios. Los archivos se nombrarán con identificador, equipo y fecha. Una misma evidencia puede respaldar varios casos si el vínculo es claro.
## Correspondencia con requisitos técnicos
El diseño físico y lógico se desarrolla en las figuras 1 y 2 y se completa con la adaptación del .pkt. El direccionamiento se resuelve mediante /27, ámbito DHCP y direcciones críticas fuera del pool. La infraestructura cableada incluye un switch y todos los equipos principales por Ethernet. Wireless incorpora dos AP con WPA2 y dos móviles.
Windows Server, la OU TFI2026, los cinco usuarios, los dos grupos y las políticas se desarrollan en los capítulos de identidad y seguridad. SMB y DHCP cubren servicios obligatorios; IIS cubre el servicio adicional. El análisis TCP IP se relaciona con capturas concretas, y el monitoreo combina tráfico, contadores y eventos.
La aceptación académica de una sola LAN sigue siendo el punto de alcance a confirmar. Las evidencias y resultados de implementación permanecen pendientes de ejecución. Para la entrega final requerida por la consigna, este Word se completará con esas pruebas y se exportará a PDF.

# 25 Diagnóstico y recuperación
## Fallas frecuentes y orden de revisión
| Síntoma | Revisión inicial | Acción de diagnóstico |
| Dirección 169.254.x.x | DHCP y enlace | Confirmar servidor activo, AP en puente y renovar |
| IP de otra red | DHCP ajeno | Aislar AP y desactivar su DHCP; revisar Wi Fi externo |
| Responde por IP pero no por nombre | DNS | Confirmar .10 como DNS y consultar registros |
| No permite unir al dominio | Edición Windows, DNS y hora | Revisar registros SRV y coherencia del reloj |
| SMB permite acceso incorrecto | Identidad, grupos y ACL | Cerrar sesiones y revisar herencia NTFS |
| Móvil tiene Wi Fi pero no llega al servidor | Aislamiento o red invitados | Verificar puente LAN y firewall del servicio |
| VM no es visible en la LAN | Conmutador virtual | Usar externo sobre Ethernet y retirar etiqueta VLAN |
| Se pierde configuración tras apagar | Guardado y persistencia | Guardar en AP y repetir reinicio controlado |
## Recuperación del laboratorio
Conservar una exportación de la configuración de cada AP, una copia del .pkt, el documento y los scripts de consulta. Respaldar los archivos de C:\TFI en un medio separado después de la demostración de permisos. Una copia de los archivos no equivale a una restauración completa de Active Directory.
Si se necesita proteger el controlador, planificar un respaldo de estado del sistema y una restauración compatible con AD DS. Los checkpoints de Hyper V pueden ser útiles para cambios controlados del laboratorio, pero no se tratarán como respaldo permanente ni se acumularán sin revisar espacio.
Ante una falla durante la exposición, verificar primero alimentación y enlaces; luego dirección y DNS; después servicio y permisos. Mantener esta secuencia permite explicar el diagnóstico por capas y evita modificar simultáneamente varias configuraciones que estaban correctas.

# 26 Comandos de verificación
## Consultas desde un cliente Windows
Los comandos siguientes son una guía para ejecutar en el equipo indicado. Sus salidas reales se guardarán como evidencia; el documento no contiene resultados simulados. Ajustar el nombre de interfaz si corresponde.
```powershell
ipconfig /all
ipconfig /release
ipconfig /renew
ping 192.168.50.10
nslookup intranet.tecno.test 192.168.50.10
nslookup -type=SRV _ldap._tcp.dc._msdcs.tecno.test
whoami
whoami /groups
Test-NetConnection SRV-01 -Port 445
Test-NetConnection intranet.tecno.test -Port 80
gpupdate /force
gpresult /r
gpresult /h "$env:USERPROFILE\Desktop\GPO-TFI.html"
```
Liberar y renovar DHCP interrumpe temporalmente la conexión y debe realizarse desde la consola local del cliente. No se ejecutará release sobre la NIC estática de SRV 01. Test NetConnection verifica el puerto; no demuestra por sí solo que el usuario tenga permiso para abrir una carpeta.
## Consultas desde SRV 01
```powershell
Get-Service DNS,DHCPServer,NTDS,W3SVC
Get-ADOrganizationalUnit -Filter 'Name -eq "TFI2026"'
Get-ADUser -Filter * -SearchBase 'OU=Usuarios,OU=TFI2026,DC=tecno,DC=test'
Get-ADGroupMember GG_Administracion
Get-ADGroupMember GG_Soporte
Get-DhcpServerv4Scope
Get-DhcpServerv4Lease -ScopeId 192.168.50.0
Get-SmbShare
Get-SmbShareAccess -Name Administracion
Get-Acl C:\TFI\Administracion | Format-List
```
Ejecutar las consultas de AD y DHCP con los módulos y privilegios adecuados. Revisar la salida antes de compartirla para excluir información ajena al laboratorio. Una falla en un comando puede deberse a un rol o módulo ausente y no necesariamente a una falla de red.

# 27 Guía de configuración por PowerShell
## Roles de servidor y creación del dominio
Este anexo ofrece comandos equivalentes a partes de los asistentes. Se ejecutan en SRV 01, de forma secuencial, con privilegios administrativos, después de configurar nombre e IP. No constituyen un script único para ejecutar sin revisar: la promoción reinicia el equipo y cambia el contexto de administración.
```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
Install-ADDSForest -DomainName 'tecno.test' `
  -DomainNetbiosName 'TECNO' -InstallDNS
```
El asistente solicitará la contraseña DSRM; no se incorpora al documento. Tras reiniciar y verificar el dominio, instalar DHCP y completar la autorización en Active Directory. Instalar IIS una vez que los servicios de identidad estén estables.
```powershell
Install-WindowsFeature DHCP -IncludeManagementTools
Add-DhcpServerInDC -DnsName 'SRV-01.tecno.test' `
  -IPAddress 192.168.50.10
Add-DhcpServerv4Scope -Name 'LAN TFI' `
  -StartRange 192.168.50.20 -EndRange 192.168.50.29 `
  -SubnetMask 255.255.255.224 -State Active
Set-DhcpServerv4OptionValue -ScopeId 192.168.50.0 `
  -DnsServer 192.168.50.10 -DnsDomain 'tecno.test'
Add-DnsServerResourceRecordA -ZoneName 'tecno.test' `
  -Name 'intranet' -IPv4Address 192.168.50.10
Install-WindowsFeature Web-Server -IncludeManagementTools
```
No ejecutar de nuevo los comandos de creación si el objeto ya existe. Completar desde las consolas el grupo de seguridad del servicio DHCP, la duración de concesión, el sitio IIS y las reglas necesarias. Los ejemplos no reemplazan el control de errores ni la inspección posterior.
## Creación de la estructura organizativa
```powershell
New-ADOrganizationalUnit -Name TFI2026 -Path 'DC=tecno,DC=test'
New-ADOrganizationalUnit -Name Usuarios `
  -Path 'OU=TFI2026,DC=tecno,DC=test'
New-ADOrganizationalUnit -Name Grupos `
  -Path 'OU=TFI2026,DC=tecno,DC=test'
New-ADOrganizationalUnit -Name Equipos `
  -Path 'OU=TFI2026,DC=tecno,DC=test'
```
Los usuarios y grupos se completarán desde Usuarios y equipos de Active Directory según la matriz del capítulo 12. No se incluyen contraseñas reutilizables ni comandos que cambien ACL sin una revisión explícita del directorio de destino.

# 28 Defensa técnica y conclusiones
## Recorrido sugerido de la demostración
Comenzar con el plano y señalar físicamente cada enlace. Explicar que ambos AP y todos los clientes comparten la misma /27. Mostrar el ámbito DHCP y una renovación real. Consultar la intranet por nombre para relacionar DNS, TCP e IIS. Luego iniciar sesión con una cuenta de cada área y demostrar un acceso autorizado y otro rechazado.
Continuar desde los dos móviles para comprobar que la conectividad inalámbrica llega a los mismos recursos con credenciales. Mostrar gpresult y una política aplicada. Finalmente, abrir una captura de Wireshark y relacionar sus paquetes con el modelo TCP IP. Las gráficas de rendimiento deberán interpretarse con el intervalo y el equipo donde fueron tomadas.
## Preguntas clave para la defensa
¿Por qué no hay router principal? Porque todos los destinos requeridos pertenecen a la misma subred local y no se exige salida externa para ejecutar los servicios. ¿Los SSID separan las redes? No: distinguen puntos de acceso y áreas, pero la LAN sigue siendo común. ¿Dónde se impide abrir la carpeta ajena? En los permisos de identidad del servidor, combinando SMB y NTFS.
¿Para qué se eligió /27? Para disponer de 30 hosts útiles, suficientes para los ocho dispositivos IP base y su crecimiento. ¿Por qué los clientes usan el DNS del servidor? Porque necesitan localizar el dominio y sus servicios internos. ¿Qué cambia si se exigen VLAN? Se requiere un nuevo diseño con enrutamiento y segmentación de red, no solamente cambiar nombres de SSID.
## Conclusión técnica
La solución integra conectividad cableada e inalámbrica con administración centralizada de identidades, direccionamiento automático, recursos compartidos, políticas y una intranet. El uso de dos routers como AP permite aprovechar equipamiento doméstico y evitar la dependencia de un router compatible con VLAN para este montaje.
La principal limitación es la ausencia de aislamiento de red entre áreas. Se compensa parcialmente mediante controles de identidad y firewall, sin afirmar que esos controles equivalgan a VLAN. El cierre del trabajo exige validar el alcance académico, actualizar Packet Tracer y completar las pruebas y evidencias de la implementación física antes de declarar el proyecto operativo.

# 29 Fuentes y documentación técnica
## Consigna y decisiones de diseño
La referencia normativa del trabajo es Trabajo Final Integrador 2026 de Redes de Información y Redes de Datos, documento de tres páginas facilitado por la cátedra. De allí se toman los requisitos, las validaciones y la entrega final en PDF. La resolución de otro grupo se utiliza únicamente como referencia de organización documental; no se trasladan sus resultados ni sus capturas a este proyecto.
Los planos, la distribución de tareas, el dimensionamiento /27 y el esquema de permisos son decisiones de diseño para TecnoSoporte. La compatibilidad de los routers se confirmará con su modelo y firmware; un manual genérico no garantiza que una función esté habilitada en un equipo del proveedor.
## Documentación oficial de consulta
[1] TP Link. How to Set Up a TP Link Router as an Access Point. Conversión a AP y desactivación de DHCP. https://www.tp-link.com/us/support/faq/1384/
[2] Microsoft Learn. Create and configure a virtual switch with Hyper V. https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/create-a-virtual-switch-for-hyper-v-virtual-machines
[3] Microsoft Learn. Install Active Directory Domain Services on Windows Server. https://learn.microsoft.com/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-
[4] Microsoft Learn. Install and configure DHCP Server on Windows Server. https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/quickstart-install-configure-dhcp-server
[5] Microsoft Learn. Password Policy. Alcance de las políticas de contraseña de dominio. https://learn.microsoft.com/windows/security/threat-protection/security-policy-settings/password-policy
Fecha de consulta de las referencias en línea: 27 de noviembre de 2026. Las rutas exactas de las consolas y las opciones disponibles deben comprobarse en la edición instalada de Windows Server y en el firmware de cada AP.
