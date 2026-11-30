# Retomar el laboratorio con las PC del equipo

Antes de presentar o reconectar el montaje, usar [Rutina antifallo inicial](rutina-antifallo-inicial.md), con chequeos y acciones condicionales por equipo. No es necesario reiniciar ASIX si todo funciona.

> **Actualización de cierre30/11:** ver [estado vigente](estado.md) y [C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Las secciones de preparación anteriores a la actualización final de esta guía son históricas; no repetir creación de servicios.

Preparado al30/11/2026. Servidor configurado y exportado; no recrear VM/bosque/cuentas/shares/GPO. El estado tras nuevo apagado/encendido y los clientes definitivos todavía deben verificarse. Consultar [estado](estado.md), [roles/IP](arquitectura.md), [evidencias](../evidencias/2026-11-30-servicios-y-respaldo.md) e [instrucciones de acceso](accesos-equipo.md).

## Montaje y orden de arranque

```text
PC física con Hyper-V → switch ADM → WAN WR850N
WA830RE → switch ADM
LAN WR850N → switch SOP adicional → PC SOP
LAN Mercusys → sector SOP (directo WR850N o switch SOP; WAN vacía)
PC SOP → TFI-Soporte o LAN libre de Soporte
PC ADM → switch ADM o TFI-Administracion
```

No cruzar switch ADM con LAN amarillo WR850N. Si se agrega switch no administrable SOP: un único uplink desde LAN WR850N, clientes y LAN Mercusys a ese switch; no enlace con ADM. El operador informó que ya conectó el switch adicional; modelo/puertos y pruebas de clientes nuevos aún no registrados. Fotografiar/etiquetar puertos reales, que pueden diferir de la numeración propuesta en el plano.

Encender red primero, después host Hyper-V, iniciar SRV-01 y esperar AD/DNS/DHCP antes de clientes. Host se conecta por ASIX a switch ADM; VM una NIC a vSwitch-ADM External con VLAN desmarcada. No seleccionar Default Switch ni WSL. Host usa DHCP en vEthernet (vSwitch-ADM), última .20; no configurar .10 en host. Server sigue fijo .10/26 gateway .1, DNS .10. Falta disponibilidad de RAM: cerrar aplicaciones; arranque VM4GB requiere margen, ya falló con host libre2,99GB y funcionó con7,01GB.

En SRV-01, comprobaciones de consulta:

```powershell
Get-Service NTDS,DNS,Netlogon,DHCPServer,W3SVC
Get-DhcpServerv4Scope
Resolve-DnsName SRV-01.tecno.test -Server 192.168.50.10
Resolve-DnsName intranet.tecno.test -Server 192.168.50.10
```

Esperado servicios Running, ámbitos Active y ambos nombres apuntando .10. No restaurar exportación por un fallo menor ni importar un DC duplicado a la misma red.

## Preparar las PC definitivas

1. Verificar edición Windows apta para dominio, nombre único y trabajo personal guardado. Home no permite unión clásica a AD. Identificar PC-ADM-01/02 y PC-SOP-01/02/03 según equipos reales; son nombres propuestos, no máquinas ya instaladas.
2. Conectar al sector correcto. IPv4/DNS automático en adaptador del laboratorio; no cambiar Server ni adaptadores virtuales ajenos. Desconectar Wi-Fi doméstico/VPN durante pruebas. En host/PC-ADM usar vEthernet; en otros equipos Ethernet/Wi-Fi correspondiente.
3. ipconfig /all: ADM .20–.49/26, gateway .1; SOP .80–.109/26, gateway .65. Ambos DHCP Server/DNS .10, sufijo tecno.test. No exigir .20/.80 exactas; son leases observadas, no reservas.
4. Verificar A de SRV-01 e intranet, SRV de LDAP y hora. Para uso normal debe elegirse DNS de la interfaz; -Server .10 se usa para diagnóstico si falla. Comparar hora UTC/local, no solo zona.
5. Unir a tecno.test con credencial autorizada, reiniciar y confirmar objeto AD. Cuenta administrativa no es cuenta cotidiana. No es necesario unir PC-SOP temporal.
6. En Active Directory Users and Computers mover solo objetos de PC clientes a TFI2026/Equipos. SRV-01 permanece en Domain Controllers. No mover usuarios ni DC como si fueran clientes.
7. Ingresar con TECNO\adm01/adm02 o sop01/sop02/sop03, cambiar contraseña temporal si se solicita. Política efectiva:12caracteres, complejidad, historial5; bloqueo5fallos/15min. Evitar intentos repetidos; DSRM no sirve para login normal. Claves por canal privado, nunca en evidencia.

## Pruebas que faltan

| Prueba | Resultado esperado |
|---|---|
| ADM: carpetas | Crear/modificar/borrar en Administracion y Comun; rechazo en Soporte |
| SOP: carpetas | Crear/modificar/borrar en Soporte y Comun; rechazo en Administracion |
| Unidades por usuario | ADM A:/Z:, SOP S:/Z:, rutas \\SRV-01\Administracion/Soporte/Comun; sin credencial embebida |
| GPO equipo | gpresult muestra TFI-Equipos; pantalla bloquea tras300s inactivo |
| GPO usuario | gpresult muestra TFI-Usuarios; mapeos y filtros por grupo efectivos |
| Intranet | http://intranet.tecno.test y prueba por IP desde cada sector/móviles |
| Móviles | DHCP del ámbito, DNS interno, SMB2/3 con credencial de sector y permisos permitidos/rechazados |
| Tras nuevo arranque | Servicios retoman, leases/opciones y aplicaciones siguen disponibles |

Ejecutar gpupdate /force y cerrar sesión/reiniciar si lo solicita. No tratar el gpupdate en Server como prueba de cliente. Para cambiar identidad SMB cerrar sesiones/conexiones de prueba y credenciales del recurso concreto; no borrar conexiones personales indiscriminadamente. No comprobar permisos con Administrator. Registrar acción, cuenta genérica, equipo, sector, hora y resultado real.

Las reglas ICMP iniciales usan .60/.120 y ya no coinciden con .20/.80. Revisar LocalAddress/RemoteAddress en los tres hosts y adaptar al interlocutor actual o reserva documentada antes de repetir pings; no apagar firewall ni abrir Any. El filtro de mapeo no reemplaza ACL: las tres shares ya tienen NTFS y SMB acotados. No se probó retiro automático de mapeo si cambia membresía; si se requiere, configurarlo/probarlo expresamente.

## Cierre que sigue pendiente

Capturas/evidencias de clientes definitivos y móviles; monitoreo/disponibilidad/eventos/IIS y captura HTTP/SMB; simulación coherente .pkt e informe final. Revisar tabla efectiva y gateway WAN provisional .10 de R-01, respaldo actualizado tras relay/SPI, seguridad WPA2/AES/WPS disponible en Mercusys y cliente Wi-Fi ADM. No conectar WAN a Internet conservando SPI IPv4 off. El laboratorio usa IIS/archivos en DC como simplificación, no modelo de producción.

## Apagar y recuperar

Shutdown del invitado, esperar Hyper-V Off, apagar host normalmente, luego desconectar red. No Turn Off forzado cuando Windows está funcionando ni Reset del router. Exportación privada D:\TFI-Respaldos\Exportacion-20261130\SRV-01 contiene configuración/discos/checkpoints; GPO privada D:\TFI-Respaldos\GPO. Restauración no ensayada, misma unidad D: que origen, no protege contra pérdida física del disco. Mantener conjunto entero VHDX/AVHDX, no borrar/fusionar manualmente.

Para que cada compañero trabaje con su IA, usar [guía de ipconfig y pruebas de cliente](guia-companeros-ias.md), con prompt y ficha de resultados. No pedir ni publicar contraseñas en los informes.

## Estado posterior: no repetir la reunión inicial

La lista de pruebas faltantes de este documento era el plan de preparación. Ya se completaron pruebas de usuarios ADM/SOP, permisos, mapeos/bloqueo y móviles, según [registro vigente](../evidencias/2026-11-30-clientes-monitoreo-cierre.md). Se hizo monitoreo y captura HTTP/SMB; informe gpresult generado, contenido completo no revisado. GPO/DHCP y exportación final informada actualizados. No volver a crear dominio/cuentas/shares.

Si se arma de nuevo: red→host→SRV-01→clientes, confirmar ARP de VM y acceso TCP80, comprobar ámbitos y BadLeases para evitar repetir agotamiento por conflictos. Mantener clientes con una interfaz de laboratorio durante diagnóstico; verificar IP actual, no asumir .81/.84 fijas. Revisar estado antes de usar backup.

Pendientes actuales: .pkt/PDF final y anexos, modelo/puertos SW-SOP, tabla efectiva/gateway WAN, seguimiento DHCP y revisión de respaldos. Bloqueo IP/reboot adicional propuestos para defensa no ejecutados. No exigir repetir todas las pruebas a compañeros que ya terminaron salvo cambio/fallo que las afecte.
