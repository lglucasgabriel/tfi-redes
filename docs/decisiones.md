# Decisiones y transición experimental

| ID | Decisión | Estado / motivo |
|---|---|---|
| D01 | Dos áreas Administración y Soporte | Conservada |
| D02 | Dos LAN /26; retirar tránsito /30 de la prueba | Cambio autorizado para simplificar a un solo router; aceptación final pendiente |
| D03 | WR850N como R-01, WAN ADM / LAN SOP | En implementación experimental, G1 pendiente |
| D04 | TL-SF1008D único switch externo, ADM | Conservada; switch interno WR850N para SOP |
| D05 | WA830RE AP-ADM; MW325R AP-SOP | Cambio autorizado tras acceso limitado a Zyxel; Zyxel reserva |
| D06 | SRV-01 virtual, una NIC ADM | Instalado en Hyper-V del host/PC-ADM; una NIC vSwitch-ADM, .10; AD/DNS verificados |
| D07 | DHCP central .10, relay R-01 LAN .65 | Menú disponible; G2 pendiente |
| D08 | Sin Internet/NAT entre LAN/VLAN/pfSense | Origen preservado en capturas ICMP de ambos receptores; otros protocolos pendientes |
| D09 | Documentación neutral y sin secretos | Obligatoria |
| D10 | Gateway WAN .10 para aceptar formulario | Provisional observado, no configuración final aprobada; Server no enruta |
| D11 | Publicar avance aun sin cierre G1 | Solicitado expresamente al cerrar sesión; no sustituye evidencia |

La configuración anterior se conserva en [histórico](historial-router-dos-lan-transito.md) y config/plan-red-anterior.json. No ejecutar esa variante ni presentar la nueva como validada. El impacto incluye roles, puertos, tabla IP, diagrama, instrucciones, simulación, cantidad de cables y validador. Migración y recuperación en [relevo](../sesiones/2026-11-29-migracion-r01.md). Respaldos privados de R-01/WA830RE informados; reset Mercusys informado por operador. No restaurar respaldos ni reiniciar a fábrica sin autorización.

## Decisiones posteriores durante las pruebas

- D12: desactivar solo SPI IPv4 de R-01, autorizado tras comprobar ruta ADM correcta y solicitudes ausentes en SOP. ADM→SOP pasó a 4/4; Windows Firewall permanece activo. Es concesión de laboratorio aislado, no configuración para WAN de Internet.
- D13: conservar IP manual de prueba .60/.120 hasta validar DHCP central; alta de otros equipos con IP única y reglas de host acotadas. Desconectar redes domésticas durante mediciones.
- D14: registrar evidencia ICMP sin NAT y repetición tras reboot como avances comprobados; conservar pendiente cierre formal G1 por gateway/tabla y G2 por relay. No declarar servicios instalados.

Detalle posterior: [sesión](../sesiones/2026-11-29-routing-verificado.md), [evidencia](../evidencias/2026-11-29-routing-verificado.md).

## Decisiones de Server y continuación

- D15: Hyper-V real en Windows Pro; SRV-01 Standard Evaluation Desktop Experience inglés, generación2, 4 GB, 2 vCPU, disco60 GB en D:. Memoria reducida desde6 GB por falta de RAM; host es la PC-ADM existente, no nuevo equipo .11.
- D16: vSwitch-ADM externo ASIX con host sharing; sin VLAN, Default Switch ni WSL para la VM del laboratorio. IP del host en vEthernet.
- D17: bosque tecno.test/TECNO creado con niveles2025, DNS/GC; contraseñas/DSRM privadas. PC-SOP temporal solo valida red/DNS por ahora, no unirla a dominio como requisito.
- D18: DHCP autorizado, ámbitos creados Inactive para revisar opciones antes de activar. Próxima prueba ADM automática primero, relay SOP después. Cambiar IP implica revisar reglas ICMP limitadas.
- D19: switch no administrable SOP permitido como ampliación futura por LAN R-01 con un solo uplink; todavía no incorporado ni probado.

La [sesión Server](../sesiones/2026-11-29-server-ad-dhcp.md) precisa hechos y pendientes posteriores a D14.

## Avances30/11 posteriores a D18

- D20: ambos ámbitos activados; DHCP central/relay probado con dos PC y DORA/giaddr .65, persistencia tras ciclo WR850N. Direcciones manuales .60/.120 sustituidas por leases .20/.80, sin reservas confirmadas.
- D21: cinco cuentas y grupos, carpetas reales C:\Datos y shares del mismo nombre, GPO clientes A/S/Z y bloqueo300s preparados; no declarar acceso/GPO alumno validado sin cliente.
- D22: IIS/intranet y DNS inverso configurados; HTTP Server/ADM y PTR probado; SOP/móviles pendientes.
- D23: respaldo GPO dentro/fuera VM y exportación completa Hyper-V conservados privadamente en D:, sin ensayo de restauración ni protección contra pérdida física de esa unidad.
- D24: operador eligió conservar claves en archivo privado al confirmar repo público. Repositorio solo con identidades e instrucciones; no inventar Administrator/Wi-Fi sin confirmación.

Último relevo: [preparación equipo](../sesiones/2026-11-30-preparacion-equipo.md).

## Decisiones y resultados de la reunión

- D25: incorporar SW-SOP no administrable por LAN R-01, sin unir sectores; pruebas de clientes y web mantenidas, modelo/puertos pendientes.
- D26: usar cuentas de dominio existentes para clientes; seleccionar grupos mediante buscador/Check Names en targeting A:/S:, sin credenciales embebidas ni mapeo manual como prueba de GPO.
- D27: aislar temporalmente enlace USB de cliente SOP y limpiar solo Declined de su ámbito tras indicar copia previa; no ampliar pool ni borrar concesiones Active. Seguimiento de causa y estabilidad pendiente.
- D28: conservar capturas Pktmon512bytes y analizarlas con Wireshark; reconocer truncamiento, duplicación y named pipe sin confundirlo con escritura de archivo.
- D29: respaldo nuevo GPO/DHCP y exportación completa a destino distinto; operador informó exportación guardada, sin restauración ensayada. No sobrescribir copia nocturna ni eliminar AVHDX.
- D30: bloqueo temporal de IP solo explicado para ensayo; no se confirmó ejecución y no se da por control aplicado.

## Prioridad03/12/2026

Guía actual: docs/guia-completa-desde-cero.md (desde raíz). SW-SOP identificado TL-SF1005DV14;8cables según topología final suministrada. TFI aprobado con8 informado. Drive autorizado con materiales/copiaDC; no inspección/restauración verificada. Imagen incluye rótulos originales por pedido expreso, prosa genérica sin nuevos secretos. Registros anteriores conservados como históricos; sus pendientes de modelo/entrega no prevalecen. No cerrar limitaciones técnicas por aprobación académica.
