# Estado de implementación — 30/11/2026, preparado para reunión con el equipo

**Servidor configurado: AD/DNS, DHCP en ambas LAN mediante relay, cinco cuentas/grupos, ACL NTFS/SMB, GPO e intranet.** Pruebas de permisos, unidades y bloqueo con clientes definitivos todavía pendientes. El equipo ya está reunido y el operador informó incorporación del switch SOP no administrable; modelo, puertos y resultados nuevos todavía por relevar. El estado de arranque actual se comprueba antes de las pruebas.

| Elemento | Estado confirmado / alcance |
|---|---|
| Red | WR850N WAN .1 ADM / LAN .65 SOP, /26; NAT off, SPI IPv4 off; forwarding entre PC capturado y persistente |
| Clientes de prueba | ADM DHCP .20 en vEthernet (vSwitch-ADM); SOP temporal DHCP .80 por TFI-Soporte. No reservas confirmadas |
| Server | .10/26 fijo gateway .1/DNS .10, Hyper-V en PC-ADM, 4GB/2vCPU, disco nominal60GB en D:; .11 solo reserva |
| AD/DNS | tecno.test/TECNO, niveles2025, A/SRV desde ambas LAN, PTR .10→SRV-01 comprobado |
| DHCP/relay | Ambos ámbitos Active; leases ADM .20 y SOP .80 Active; opciones correctas; DORA/giaddr .65 capturado; persiste tras ciclo WR850N según operador |
| G2 | Funcional verificado con dos PC; cierre integrado móviles/clientes finales pendiente |
| OU/grupos/cuentas | TFI2026/Usuarios/Grupos/Equipos; GG_Administracion adm01/adm02, GG_Soporte sop01/02/03 confirmado |
| Archivos | C:\Datos\Administracion/Soporte/Comun; NTFS Modify por grupo(s), admins/SYSTEM Full; SMB Change por grupo(s), admins Full; acceso alumno no probado |
| GPO clientes | TFI-Equipos300s en OU Equipos; TFI-Usuarios A/S/Z por grupo en OU Usuarios; aplicación real pendiente |
| Política dominio | Consulta efectiva: mínimo12, historial5, complejidad, umbral5, duración/ventana15min; estado separado Allow Administrator account lockout por reconfirmar |
| IIS | TFI-Intranet C:\TFI\Intranet, HTTP80 sin host header; localhost y nombre en Server/ADM funcionan; SOP/móviles pendientes |
| Salud DC | dcdiag pasó Connectivity, Advertising, SysVolCheck, NetLogons, Services; no diagnóstico exhaustivo |
| GPO backup | Cuatro objetos sin error, C:\TFI\Respaldos\GPO y copia host D:\TFI-Respaldos\GPO confirmada |
| Exportación | D:\TFI-Respaldos\Exportacion-20261130\SRV-01, tres carpetas esperadas; no restauración ensayada ni copia en otra unidad |
| Pendientes G1/AP | Tabla efectiva/gateway WAN .10 provisional; seguridad exacta Mercusys y cliente Wi-Fi ADM; no repetir pruebas ya conseguidas sin motivo |
| Entrega | Clientes/móviles, monitoreo, .pkt e informe final pendientes |

## Retomar

Usar [guía para el equipo](retomar-con-equipo.md) e [instrucciones de acceso](accesos-equipo.md). Encender red→host→SRV-01→clientes. Comprobar servicios tras apagado y luego DHCP/DNS/hora, unión al dominio, objetos en OU Equipos, login/cambio inicial, matriz de permisos y GPO. Server queda en Domain Controllers. No recrear nada por leer un procedimiento histórico.

Las IP .60/.120 ya son históricas; revisar reglas ICMP antes de usarlas con clientes .20/.80 u otras concesiones. No apagar firewalls. Acceso por IP/nombre/sector no sustituye validar permisos con usuario común. Credenciales confirmadas en archivo privado fuera del repo; claves administrativas/Wi-Fi no verificadas no se inventan.

Registro completo: [sesión](../sesiones/2026-11-30-preparacion-equipo.md) y [evidencias F01–F20](../evidencias/2026-11-30-servicios-y-respaldo.md). Relevos del29/11 conservan sus estados anteriores. Ninguna prueba adicional o restauración se ejecutó por publicar documentación.

## Inicio de pruebas con compañeros

Cada compañero debe leer [la guía de conexión e ipconfig para su IA](guia-companeros-ias.md), elegir sector, dejar IP/DNS automáticos y devolver resultados de su adaptador real. DHCP lo entrega SRV-01 .10; relay WR850N sirve SOP. Nuevo switch SOP conectado según operador; sin prueba de sus nuevas PC aún. WR940N V6 solo consultado, se conserva WR850N. No repetir pasos de creación de servicios ni trasladar .20/.80 como IP manuales. Claves siguen por canal privado.
