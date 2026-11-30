# Fuentes oficiales

## Académica

- [Trabajo Final Integrador 2026](../consigna/TFI-Redes-2026.pdf), fuente original provista para este proyecto. La consigna prevalece sobre ejemplos.

## Equipos

- [TL-WR850N V2, manual](https://static.tp-link.com/2020/202012/20201216/1910020832_TL-WR850N%28SP%29%202.0_UG_REV2.0.0.pdf): referencia de rutas y funciones; no garantiza disponibilidad en otra revisión/firmware.
- [MW325R V2, manual](https://static.mercusys.com/manual/1910080033_MW325R%28EU%29_UG_REV2.0.020190409071419.pdf): referencia de interfaces y rutas. No demuestra relay ni NAT desactivable en el equipo real.
- [TL-SF1008D, ficha](https://www.tp-link.com/us/home-networking/8-port-switch/tl-sf1008d/): switch de ocho puertos, Auto MDI/MDIX.
- [TL-WA830RE V2, manual](https://static.tp-link.com/res/down/doc/TL-WA830RE_V2_UG.pdf): Access Point; cotejar revisión real.
- [Zyxel, guía genérica VMG](https://download.zyxel.com/VMG3625-T50B/user_guide/VMG3625-T50B_2.pdf): contexto de la familia, **no manual del VMG5940-T20K**. No usarla como prueba de sus menús o compatibilidad.

No se dispone de documentación oficial específica que confirme todas las funciones del firmware del Zyxel ahora en reserva. Registrar la interfaz real. Nunca usar un manual de otro modelo para afirmar una función ya verificada.

## Servidor, routing y servicios

- [Microsoft: AD sobre NAT](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/support-for-active-directory-over-nat). Microsoft indica que no probó ni da soporte a Active Directory sobre NAT. Por eso el diseño exige routing sin traducción entre sectores.
- [Microsoft: AD DS](https://learn.microsoft.com/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-).
- [Microsoft: DHCP](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/quickstart-install-configure-dhcp-server).
- [Microsoft: puertos de dominio](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/config-firewall-for-ad-domains-and-trusts).
- [Microsoft: conmutador Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/create-a-virtual-switch-for-hyper-v-virtual-machines).
- [Microsoft: políticas de contraseña](https://learn.microsoft.com/windows/security/threat-protection/security-policy-settings/password-policy).
- [Cisco: DHCP relay](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipaddr_dhcp/configuration/15-s/dhcp-15-s-book/config-dhcp-relay.html), referencia conceptual/IOS para simulación, no comando aplicable al firmware doméstico.

Los valores IP, nombres genéricos, pools y criterios de aceptación son decisiones del proyecto; se prueban en el montaje. No constituyen resultados observados.

## Clientes, monitoreo y cierre

- [Microsoft: Remove-DhcpServerv4Lease](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/remove-dhcpserverv4lease?view=windowsserver2025-ps): combinación ScopeId y BadLeases para retirar solo rechazadas del ámbito; no omitir el segundo parámetro.
- [Microsoft: Export-DhcpServer](https://learn.microsoft.com/en-us/powershell/module/dhcpserver/export-dhcpserver): configuración y datos de concesiones con Leases; no equivale a restauración ensayada.
- [Wireshark: instalación en Windows](https://www.wireshark.org/docs/wsug_html_chunked/ChBuildInstallWinInstall.html): Npcap para captura en vivo, no necesario para abrir un archivo guardado; versión instalada observada en el laboratorio, no inferida del manual.
- [Apple: acceso a servidor mediante Archivos](https://support.apple.com/es-cl/guide/iphone/iphe9aff429a/ios): servidor local y autenticación del usuario; no unión del iPhone al dominio.
- [Cx Explorador, ficha del desarrollador en Google Play](https://play.google.com/store/apps/details?id=com.cxinventor.file.explorer&hl=es): soporte de acceso SMB; la prueba efectiva del móvil se registra por separado.

Las fuentes explican capacidades/comandos. Los resultados reales se sustentan en [C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md), no en haber leído la documentación del fabricante.
