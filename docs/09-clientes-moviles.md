# 09 Clientes Windows y móviles

> **Actualización de cierre30/11:** ver [estado vigente](estado.md) y [C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Las secciones de preparación anteriores a la actualización final de esta guía son históricas; no repetir creación de servicios.

Antes de DHCP/AD, seguir [incorporación de dispositivos](incorporar-dispositivos.md): conexión por sector, IP manual única, rutas y reglas ICMP. Los rangos automáticos siguientes ya se comprobaron con dos PC; clientes definitivos y móviles aún deben validarlos.

## Clientes cableados

1. Verificar G1/G2, DNS .10 y hora correcta. Windows Home no admite unión clásica a AD: usar Pro, Education, Enterprise u otro cliente compatible con la consigna.
2. Renombrar equipos a PC-ADM y PC-SOP, reiniciar si se solicita.
3. Verificar ipconfig /all: PC-ADM en .20-.49/26 con gateway .1; PC-SOP en .80-.109/26 con gateway .65. Ambos DNS .10 y sufijo tecno.test.
4. Probar resolución del servidor, intranet y registros SRV desde ambos clientes. Confirmar que no queda un adaptador Wi-Fi conectado a otra red que esté ocultando un fallo del montaje.
5. Desde propiedades del sistema unir a dominio tecno.test con una cuenta autorizada. Reiniciar e iniciar sesión con TECNO\adm01 o TECNO\sop01 según prueba.
6. En AD mover los objetos de las PC a OU Equipos. Comprobar whoami, grupos y aplicación de GPO.
7. Abrir recursos por nombre, probar permisos positivos y negativos. El mínimo de consigna es un cliente unido; el objetivo del diseño es demostrar dominio desde ambas LAN.

## Dos móviles

1. Conectar uno a TFI-Administracion y otro a TFI-Soporte, ambos con DHCP automático.
2. Registrar IP/máscara/gateway/DNS y comprobar su concesión en SRV-01. Si el sistema cambia MAC privada, conservarla durante la prueba o documentar el cambio.
3. Usar aplicación de archivos compatible con SMB 2/3. No habilitar SMB1 para compensar una aplicación antigua.
4. Agregar SRV-01.tecno.test o .10 como destino, dominio TECNO y cuenta genérica del área. No publicar la contraseña.
5. Probar lectura y creación/edición de archivos según la aplicación. Intentar abrir carpeta del otro grupo y registrar rechazo.
6. Abrir intranet.tecno.test en navegador. Probar por IP solo para distinguir DNS de servicio; el uso normal debe resolver nombres.

Los móviles se autentican contra SMB con credenciales de AD; no se afirma que estén unidos al dominio como Windows. El aviso «sin Internet» es esperado en este montaje aislado. Si los datos móviles o un VPN cambian el recorrido, desactivarlos temporalmente durante la prueba local y restaurar después.

## Resultado esperado

Clientes y móviles alcanzan los servicios internos desde ambas LAN, reciben el ámbito correcto y respetan permisos por identidad. Conectarse al SSID por sí solo no demuestra nada de lo anterior.

## Estado de clientes al corte histórico Server/DHCP29/11

DNS A/SRV hacia .10 respondió en ambas PC manuales. La PC-SOP es temporal; no se unió al dominio ni se instaló software para esas consultas. Cliente definitivo y su unión siguen pendientes. ADM física aloja Hyper-V y usa vEthernet (vSwitch-ADM) .60; prueba automática de ADM indicada pero no ejecutada. Ajustar reglas ICMP si cambia .60. No registrar como ya recibido un pool de DHCP hasta ver ipconfig /all y lease en .10.

## Estado vigente30/11

ADM física/host obtuvo DHCP .20, SOP temporal .80, ambos con opciones y lease confirmados; relay capturado/persistente. No son reservas. SOP temporal apagable, no se unió al dominio. Los clientes definitivos de la reunión deben unirse y probar cuentas, shares/GPO e intranet; seguir [guía del equipo](retomar-con-equipo.md). No repetir instrucciones de IP manual anteriores como estado actual. Claves por [canal privado](accesos-equipo.md).

## Resultado posterior de la reunión

Login de cuentas adm01/02 y sop01/02, recursos por identidad y mapeos probados según [C01–C12](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Android/iPhone: operador confirmó que funcionaron intranet y carpetas desde ambos sectores después del procedimiento; capturas detalladas todavía fuera del repo. Las secciones anteriores que decían pendientes corresponden a preparación, no próximos pasos actuales.

iPhone usó guía Archivos → Explorar → Conectarse al servidor; Android guía Cx → Red → Remoto/SMB, destino .10, usuario de sector no invitado. Si dominio es campo separado: TECNO y logon simple; de lo contrario TECNO\usuario. Usar contraseña actual tras primer cambio, no revelar claves en capturas. SMB por IP es una prueba útil de servicio; nombre y autenticación Kerberos requieren evaluación separada. No habilitar SMB1.

Para unión a dominio se usó credencial autorizada de administración; después login con usuario de sector. «Debe cambiar contraseña» al unir con una cuenta alumno no se resuelve usando DSRM. Home no soporta unión clásica. Los móviles no se unieron al dominio.
