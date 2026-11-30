# Evidencia revisada — servicios y preparación del equipo — 30/11/2026

Fuentes: texto terminal, capturas de configuración y confirmaciones del operador; no operación remota. Extractos normalizados sin nombres personales/MAC de clientes, claves, DSRM ni payload DHCP completo que codifica identificadores. Relevo completo en [sesión](../sesiones/2026-11-30-preparacion-equipo.md).

| ID | Prueba | Resultado / límite |
|---|---|---|
| F01 | Activación ámbitos | Ambos Active, pools ADM .20–.49 / SOP .80–.109, /26, 8h |
| F02 | Cliente ADM automático | .20/26 gateway .1, DNS/DHCP Server .10, sufijo tecno.test; lease .20 Active en servidor |
| F03 | Relay R-01 | Modo Relay destino .10 guardado según operador; mantiene LAN .65 |
| F04 | Cliente SOP automático | .80/26 gateway .65, DNS/DHCP Server .10, sufijo tecno.test; lease .80 Active en servidor |
| F05 | DNS tras DHCP SOP | A SRV-01.tecno.test→.10 en consulta explícita a .10 |
| F06 | Captura DHCP Server | Pktmon512 bytes, sin filtros;682 eventos, sin pérdidas; DORA y giaddr confirmados en hex |
| F07 | Persistencia relay | Tras ciclo alimentación WR850N, renovación SOP con todos los campos válidos según operador; no segunda captura después del ciclo |
| F08 | OU/grupos | Capturas muestran TFI2026/Usuarios/Grupos/Equipos y grupos sector; protección de las cuatro OU confirmada por procedimiento |
| F09 | Membresías | Get-ADGroupMember: GG_Administracion adm01/adm02, GG_Soporte sop01/sop02/sop03 |
| F10 | ACL NTFS | icacls: Administrators y SYSTEM (OI)(CI)(F); sector(es) (OI)(CI)(M), sin entradas generales Users |
| F11 | ACL SMB | Get-SmbShareAccess: Administrators Full, sector(es) Change; shares apuntan a C:\Datos |
| F12 | TFI-Equipos | GPO vinculada/habilitada a Equipos;300s configurado según operador; sin gpresult cliente |
| F13 | TFI-Usuarios | Lista A/S/Z Update y rutas en captura; filtro User in group de Administración visible; filtro Soporte por procedimiento confirmado |
| F14 | Política dominio | gpupdate exitoso; mínimo12, historial5, complejidadTrue, umbral5, duración/ventana15min en consulta efectiva |
| F15 | IIS local/ADM | Página visible localhost; operador confirmó por intranet.tecno.test en Server y ADM. SOP/móviles pendientes |
| F16 | DNS inverso | PTR10.50.168.192.in-addr.arpa→SRV-01.tecno.test, Answer TTL3600 |
| F17 | dcdiag parcial | Passed Connectivity, Advertising, SysVolCheck, NetLogons y Services |
| F18 | Backup GPO | Cuatro objetos con CreationTime02:33; nombres vacíos por propiedad errónea del formato, no error del cmdlet; copia host confirmada |
| F19 | Cadena virtual | Diferencial16781410304bytes, padre Dynamic37748736bytes sin otro padre; disco nominal60GB |
| F20 | Exportación VM | Export-VM completó sin errores; carpetas Snapshots/Virtual Hard Disks/Virtual Machines presentes a02:47; restauración no probada |

## DORA decodificado en el receptor SRV-01

Archivo privado TFI-DHCP-20261130-004134, intercambio a00:42:24. Identificador común **0xE00B9F04**; opción53 decimal (hex35), tamaño1, valores1/2/3/5. Se eliminaron observaciones duplicadas del mismo paquete por componentes Windows.

| Mensaje | Origen → destino UDP observado en Server | giaddr | yiaddr |
|---|---|---|---|
| Discover (1) | .1:67 → .10:67 | 192.168.50.65 | 0.0.0.0 |
| Offer (2) | .10:67 → .65:67 | 192.168.50.65 | 192.168.50.80 |
| Request (3) | .1:67 → .10:67 | 192.168.50.65 | 0.0.0.0 |
| ACK (5) | .10:67 → .65:67 | 192.168.50.65 | 192.168.50.80 |

Bytes revisados: giaddr `c0 a8 32 41` (.65), yiaddr oferta/ACK `c0 a8 32 50` (.80), máscara `ff ff ff c0` (/26), lease opción51 `00 00 70 80` (28800s). Opciones003=.65,006=.10,015=tecno.test. La IP externa de salida relay .1 no debe confundirse con giaddr .65. Se observó también un paquete .80:68→.10:67 antes del DORA, sin clasificar su tipo con el extracto inicial.

Conclusión funcional: DHCP central sirve dos PC en sus ámbitos, el relay identifica correctamente SOP y persiste tras reinicio de R-01 según operador. G2 conserva cierre integrado pendiente de móviles/clientes finales. Configuración SMB/GPO no equivale a validación de permisos/bloqueo/unidades desde cuentas de alumnos. Intranet probada desde ADM, no aún SOP/móviles. Exportación presente, sin prueba de restauración ni copia en otra unidad.
