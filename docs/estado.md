# Estado de implementación — 29/11/2026, pausa antes de probar DHCP

**SRV-01 instalado; dominio tecno.test operativo en el servidor y DNS A/SRV comprobado desde ambas redes. DHCP instalado/autorizado con dos ámbitos configurados, todavía Inactive en el último resultado.**

| Elemento | Estado |
|---|---|
| Topología | WR850N WAN .1/26 ADM / LAN .65/26 SOP; switch ADM TL-SF1008D; WA830RE .2 / Mercusys .66 |
| Red básica | ICMP bidireccional sin NAT en flujos entre PC, repetido tras reboot R-01; SPI IPv4 off; firewalls Windows activos |
| Host y PC-ADM | Misma PC Windows Pro con Hyper-V; .60/26 en vEthernet (vSwitch-ADM) gateway .1; .11 sigue reservado, no aplicado |
| VM | SRV-01, generación2, 2 vCPU, 4096 MB, disco60 GB en D:, una NIC a vSwitch-ADM External ASIX; VLAN desmarcada indicada |
| Sistema | Windows Server 2025 Standard Evaluation Desktop Experience en inglés; nombre SRV-01; zona Argentina Standard Time |
| Red Server | .10/26 fija, gateway .1, DNS .10; ping a AP .2 4/4 y SOP→Server 4/4 informado |
| AD/DNS | Bosque tecno.test, NetBIOS TECNO, niveles2025, DNS/GC; NTDS/DNS/Netlogon Running |
| Consultas DNS | A SRV-01 .10 y SRV LDAP puerto389 correctos localmente y desde ADM/SOP, con servidor explícito .10 |
| DHCP | Running y autorizado .10; LAN-ADM .20–.49 y LAN-SOP .80–.109/26, 8h; **ambos Inactive**, opciones003/006/015 comprobadas |
| Próximo paso | Activar ámbitos y pasar solo cliente ADM físico a automático en vEthernet (vSwitch-ADM); sin resultado aún |
| PC-SOP | Temporal .120/26 Wi-Fi TFI-Soporte, gateway .65; no es cliente final ni se unió a dominio |
| Relay / G2 | Relay menú observado, no configurado; ninguna concesión verificada; G2 pendiente |
| G1 formal | Capturas/pings logrados; pendiente tabla efectiva/gateway WAN .10, que no es router válido |
| Otros servicios | OU/cuentas/grupos, SMB/permisos, GPO, IIS/intranet/PTR, clientes/móviles y entrega pendientes |

## Retomar exactamente aquí

1. En SRV-01 consultar Get-DhcpServerv4Scope y activar ambos ámbitos si siguen Inactive. No volver a crearlos.
2. Probar DHCP primero en ADM físico: IPv4 y DNS automáticos en **vEthernet (vSwitch-ADM)**, renovar esa interfaz, inspeccionar ipconfig /all y concesión del servidor. Esperado .20–.49/26, gateway .1, DNS/DHCP Server .10, sufijo tecno.test. Procedimiento en [DHCP](07-dhcp-relay.md).
3. Mantener Server .10 fijo y SOP .120 manual. Al cambiar IP de ADM, adaptar las reglas ICMP limitadas a .60 antes de diagnosticar nuevos pings. Las reglas de roles son independientes de ICMP.
4. Configurar relay R-01 LAN .65 hacia .10; probar DHCP SOP y capturar DORA/giaddr. No habilitar DHCP alternativo en AP/router, no cambiar arquitectura si relay falla sin registrar decisión.
5. Continuar usuarios/permisos, clientes definitivos y servicios restantes. Verificar reloj/sincronización, respaldo de Server y R-01, seguridad exacta Mercusys y cliente Wi-Fi ADM; cerrar ruta/gateway WAN pendiente.

Fuente actual: [sesión Server](../sesiones/2026-11-29-server-ad-dhcp.md) y [evidencias S01–S22](../evidencias/2026-11-29-server-ad-dhcp.md). [Migración](../sesiones/2026-11-29-migracion-r01.md) y [routing](../sesiones/2026-11-29-routing-verificado.md) conservan sus estados históricos. La pausa es operativa para retomar; no hay recordatorio programado ni pruebas ejecutadas por esta edición documental.
