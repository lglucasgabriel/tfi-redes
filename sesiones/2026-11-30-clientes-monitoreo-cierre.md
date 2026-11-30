# Relevo: pruebas reales, monitoreo y cierre del montaje

## Base y alcance

Continúa la [preparación](2026-11-30-preparacion-equipo.md) y el [inicio de reunión](2026-11-30-inicio-pruebas-clientes.md). Fuente: conversación operativa, capturas y salidas entregadas el30/11. [Evidencia C01–C20](../evidencias/2026-11-30-clientes-monitoreo-cierre.md) distingue observación directa y confirmación del operador. No nombres personales ni claves en Git.

## Logrado

- Clientes compatibles unidos a tecno.test y sesiones adm01/adm02/sop01/sop02; cinco usuarios existentes, sop03 sin login individual demostrado.
- Objetos PC a TFI2026/Equipos, usuarios en Usuarios. Mapeos A/Z ADM y S/Z SOP y permisos positivos/negativos comprobados según confirmaciones. Corrección de selección de grupos en targeting, sin crear shares/GPO nuevas.
- Móviles Android/iPhone: operador confirmó pruebas de intranet y carpetas de ambos sectores. Capturas conservadas por equipo; faltan adjuntos individuales en repo.
- Recuperación externa de VM al reiniciar ASIX del **host**, tras control ARP host/guest y bypass de switch; montaje ADM restaurado y acceso mantenido.
- Perfmon CPU/memoria/red, Wireshark HTTP200/SMB lecturas y disponibilidad10/10 HTTP200 (media27.3ms). Servicios de cinco roles Running.
- DHCP LAN-SOP saturado por24 Declined y6 Active; limpieza acotada BadLeases recuperó24 libres/20% uso. Reincorporación Ethernet de cliente SOP, Wi-Fi off y estabilidad informada.
- Cuatro GPO respaldadas a15:01; DHCP XML exportado. Cadena activa consultada18.81GiB (AVHDX2.65+VHDX16.16), D:42.48GiB libres antes de exportar. Exportación de cierre después informada como guardada.

## Precauciones y pendientes

Conflictos de .81 repetidos tras cerrar sesión; evento4199 apunta a MAC USB Ethernet de otra PC, pero no se probó causa raíz. No afirmar que tenía IP manual: DHCP automático y .84 observados. Mantener una sola interfaz de laboratorio durante diagnóstico y observar BadLeases si reaparece. No reemplazar esto por ampliación del pool, desactivación DAD, firewall global o DHCP paralelo.

PC con Home no puede unirse al dominio; hubo transición informada a Pro y posterior login. Credencial para **unión** es administrativa autorizada; cuenta sector para **inicio de sesión** posterior y cambio inicial. DSRM es recuperación. No cambiar contraseña administrativa por un mensaje que afectaba una cuenta de alumno.

Al copiar archivos en casa: iniciar SRV-01 y entrar directamente en C:\Datos; acceso host por UNC requiere red adecuada. Preservar cadena completa de discos; no borrar AVHDX. Cambió la cadena activa frente a la consulta nocturna: no se infiere ni se realizó manualmente una fusión.

Permanece abierta tabla/ruta WAN provisional, revisión específica KDC7/NTLM, listado final de exportación/copia de GPO al host, inspección de HTML gpresult de equipo/usuario, modelo/puertos de SW-SOP, WPS AP-SOP y Packet Tracer/PDF. El operador está ensayando con host y un cliente SOP; no se afirma apagado/desmontaje definitivo.

Se dieron pasos para bloqueo temporal de IP mediante regla Inbound Block en SRV-01 y su eliminación. **No se confirmó ejecución**, no figura como control implementado ni prueba aprobada. Tampoco se confirmó el ensayo adicional de reinicio de R-01 propuesto al final.

## Próximo paso

Crear/revisar .pkt coherente con un router, dos /26, dos switches y dos AP; servidor simulado no prueba AD/SMB/GPO. Completar PDF con evidencia revisada y límites. No repetir instalación de servicios, promoción o creación de usuarios. [Pendientes y aceptación](../docs/estado.md).

## Verificación documental

Actualización posterior a la publicación: segundo episodio de enlace/SMB documentado en [R01–R10](../evidencias/2026-11-30-recuperacion-smb.md), acceso S:/Z: recuperado informado y [rutina antifallo inicial](../docs/rutina-antifallo-inicial.md) preparada. Sin causa definitiva ni cambios de ACL; el bloqueo temporal por IP no se ejecutó según aclaración expresa del operador.

Actualización revisada contra origin/main después de la guía de compañeros publicada. Validador del repo pasó vínculos, direccionamiento, pools, PDF académico e imagen; revisión adicional comprobó CSV de diez filas, estadísticas, JSON, XML SVG y ausencia de nombres/contraseñas conocidos en texto público. Se analizaron sintácticamente 25 bloques PowerShell sin ejecutarlos (0 errores). git diff --check sin errores. Dos PNG previamente revisados visualmente adjuntos; capturas con rutas personales y respaldos quedan fuera. Estas comprobaciones validan documentación, no repiten pruebas de equipos ni restauración.
