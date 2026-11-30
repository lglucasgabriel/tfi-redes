# Segundo incidente de enlace y recuperación de SMB — 30/11/2026

Continuación de [C01–C20](2026-11-30-clientes-monitoreo-cierre.md), posterior a la publicación del cierre. Fuentes: salidas/capturas aportadas y confirmación final de acceso, sin MAC/hostnames personales.

| ID | Observación | Alcance |
|---|---|---|
| R01 | sop01 intentó Z: a \\SRV-01\Comun; error «nombre del dispositivo local ya se está utilizando». UNC también falló, TCP445 agotó espera | No era evidencia suficiente de permisos ni de solo letra ocupada |
| R02 | Operador aclaró que nunca creó TFI-Bloqueo-Prueba | El bloqueo temporal propuesto antes sigue sin ejecución confirmada; no atribuirle la caída |
| R03 | Se propuso reinicio normal de Server; usuario informó persistencia | No se recibió secuencia completa del reboot; no presentar reinicio como solución |
| R04 | En SRV-01, ping a .1 dio error desde .10/timeout y ARP MAC nula Incomplete | Mismo síntoma de falta de resolución local del primer incidente |
| R05 | Tras indicar Restart-NetAdapter en HOST ASIX, ARP .1 mostró MAC válida Reachable; ping continuó sin responder | Recuperación de resolución externa; ping no equivale a disponibilidad de SMB |
| R06 | SRV-01 LanmanServer Running y TCP445 escuchando en ::. Cliente .84/26, gateway .65, Ethernet2, Wi-Fi desconectado; TCP80 True pero445 fallaba | Configuración IP del lado SOP y web operativas; listener por sí solo no prueba acceso IPv4 desde red |
| R07 | Ethernet de Server DomainAuthenticated; FPS-SMB-In-TCP habilitada Domain/Private/Public, direcciones Any; variante V2 Private deshabilitada | No se agregó regla Allow duplicada ni se apagó firewall; no es auditoría exhaustiva de todos los filtros |
| R08 | HOST .20/vEthernet probó .10:445 con True; salida también mostraba reinicio de Ethernet físico | SMB accesible desde ADM/host, diferente al resultado SOP anterior |
| R09 | Wireshark en Ethernet de Server con filtro de visualización TCP445/IP .84 mostró SYN .84→.10, SYN/ACK .10→.84 y ACK; luego FIN del cliente y ACK/RST del Server, además de keepalive | En ese momento la nueva conexión TCP se estableció. No prueba negociación SMB/autenticación ni identifica por qué el resultado anterior expiró |
| R10 | Operador confirmó que S: y Z: abrieron | Recuperación funcional final informada. Se había indicado reparar Z: solo si UNC abría; no se confirmó ejecución de net use /delete o gpupdate, no atribuirles causalidad |

Se redactó [rutina antifallo inicial](../docs/rutina-antifallo-inicial.md) con separación HOST/Server/cliente, chequeos previos y acciones condicionales. No prometer eliminación definitiva del fallo. No se probaron cambios de controlador, energía USB, reemplazo de ASIX ni una nueva regla de firewall. No hubo cambios informados en ACL de carpetas. Mantener seguimiento de recurrencia y ensayo de arranque antes de defender.
